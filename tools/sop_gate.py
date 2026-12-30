#!/usr/bin/env python3
"""Validate the paper's declared dependencies and open question, then exercise negative cases."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")

ROOT = Path(__file__).resolve().parents[1]
DAG_PATH = ROOT / "docs/governance/THEOREM_DAG.json"
HEADER = re.compile(
    r"^% \\uses\{([^}]*)\}\n\\begin\{(theorem|proposition|corollary|lemma|remark)\}"
    r"\[([^\n]+); (Open|Measured|Conditional|Unconditional)\]\\label\{([^}]+)\}", re.M)
ENV = re.compile(r"\\begin\{(?:theorem|proposition|corollary|lemma|remark)\}")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique_keys(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate DAG key")
    return dict(pairs)


def tex_body(meta):
    target = re.sub(r"\$\$(.*?)\$\$", lambda m: r"\[" + m[1] + r"\]", meta["target"], flags=re.S)
    return "\n\n".join((meta["statement"], target, meta["consequence"]))


def markdown(key, meta):
    return (f"# Open Statements\n\n## Open Target (\x60{key}\x60)\n\n"
            f"{meta['statement']}\n\n{meta['target']}\n\n{meta['consequence']}\n\n"
            "**Current standing** — Open.\n")


def validate(dag, text, md):
    # A full-line \uses declaration is dependency metadata. Ordinary comments
    # may quote the paper's labels or theorem environments as examples.
    text = re.sub(r"(^% \\uses\{[^{}\n]*\}$|\\[^\n])|%[^\n]*", r"\1", text, flags=re.M)
    nodes, frontier = dag["nodes"], dag["open"]
    require(nodes and len(frontier) == 1 and not nodes.keys() & frontier.keys(), "invalid partitions")
    graph = {**nodes, **frontier}
    done, visiting = set(), set()

    def visit(k):
        require(k in graph and k not in visiting, f"cycle or unknown dependency at {k}")
        if k in done:
            return
        visiting.add(k)
        deps = graph[k]["deps"]
        require(len(deps) == len(set(deps)), f"duplicate edge at {k}")
        for dep in deps:
            require(dep not in frontier, f"open prerequisite at {k}")
            visit(dep)
        visiting.remove(k)
        done.add(k)

    for k in graph:
        visit(k)
    headers = list(HEADER.finditer(text))
    require(len(headers) == len(ENV.findall(text)) == len(graph), "untyped or missing environment")
    seen = set()
    for h in headers:
        raw, env, title, standing, key = h.groups()
        require(key in graph and key not in seen, f"unknown or duplicate label {key}")
        require(text.count(r"\label{" + key + "}") == 1, f"label multiplicity for {key}")
        seen.add(key)
        meta = graph[key]
        expected = "open" if key in frontier else meta["standing"]
        require(standing.lower() == expected and (key in frontier) == key.startswith("open:"),
                f"wrong standing for {key}")
        require((key in frontier) == (env == "remark") == (standing == "Open"),
                f"invalid environment at {key}")
        # Each prerequisite is a graph edge. Reordering the list preserves
        # those edges. A duplicate cannot stand in for a missing prerequisite.
        declared = [label.strip() for label in raw.split(",")] if raw.strip() else []
        require(sorted(declared) == sorted(meta["deps"]), f"dependency mismatch at {key}")
        if key in frontier:
            require(title == "Exact Open Frontier", "unknown endpoint heading")
            require(text[h.end():].startswith("\n" + tex_body(meta) + "\n" + r"\end{remark}"),
                    "endpoint domain, target or consequence changed in paper")
            require(md == markdown(key, meta), "OPEN_STATEMENTS.md differs from the paper's open question")


def mutations(dag, text, md):
    k, meta = next(iter(dag["open"].items()))
    start = text.index(r"\label{" + k + "}")
    for phrase in (meta["statement"], meta["consequence"], tex_body(meta).split("\n\n")[1]):
        i = text.index(phrase, start)
        yield text[:i] + "Altered " + text[i:], md
    yield text.replace("Exact Open Frontier; Open", "Exact Open Frontier; Unconditional"), md
    yield text.replace(r"\label{" + k + "}", ""), md
    yield text + "\n" + r"\label{" + k + "}", md
    yield text.replace(r"% \uses{", r"% \uses{missing,", 1), md
    yield text, md + "This problem has been solved.\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--latex", action="store_true")
    args = parser.parse_args()
    dag = json.loads(DAG_PATH.read_text(), object_pairs_hook=unique_keys)
    paper = ROOT / dag["paper"]
    text = paper.read_text()
    md = (ROOT / "OPEN_STATEMENTS.md").read_text()
    validate(dag, text, md)
    for header in HEADER.finditer(text):
        # "Conditional" also occurs inside "Unconditional". Check the
        # declaration itself and require a failure on this very claim.
        if header[4] == "Unconditional":
            wrong = text[:header.start(4)] + "Conditional" + text[header.end(4):]
            try:
                validate(dag, wrong, md)
            except ValueError as error:
                require(str(error) == f"wrong standing for {header[5]}", str(error))
            else:
                raise ValueError(f"accepted a change of standing for {header[5]}")
        labels = header[1].split(",")
        if len(labels) < 2:
            continue
        before, after = text[:header.start(1)], text[header.end(1):]
        validate(dag, before + ", ".join(reversed(labels)) + after, md)
        duplicate = [labels[0], *labels[:-1]]
        try:
            validate(dag, before + ",".join(duplicate) + after, md)
        except ValueError as error:
            require(str(error) == f"dependency mismatch at {header[5]}", str(error))
        else:
            raise ValueError(f"accepted a repeated edge replacing a prerequisite at {header[5]}")
    for count, (t, m) in enumerate(mutations(dag, text, md), 1):
        try:
            validate(dag, t, m)
        except ValueError:
            continue
        raise ValueError(f"accepted mutation {count}")
    print(f"LTX-0/1 PASS: {len(dag['nodes'])} typed nodes, one synchronized open target, "
          f"{count} rejected mutations. Proof review remains separate.")
    if args.latex:
        tectonic = shutil.which("tectonic")
        require(tectonic, "LTX-4 requires tectonic")
        with tempfile.TemporaryDirectory() as td:
            res = subprocess.run([tectonic, "--untrusted", "--keep-logs", "--keep-intermediates",
                                  "--outdir", td, str(paper)], env=dict(os.environ, SOURCE_DATE_EPOCH="0"),
                                 capture_output=True, text=True)
            log = Path(td) / (paper.stem + ".log")
            output = res.stderr + res.stdout
            require(res.returncode == 0 and log.is_file(), output)
            combined = log.read_text(errors="replace") + output
            bad = re.findall(r"(?im)^.*(?:undefined (?:references?|citations?)|"
                             r"(?:reference|citation).*undefined|multiply defined|"
                             r"overfull \\[hv]box).*", combined)
            require(not bad, "\n".join(bad))
            pdf = Path(td) / (paper.stem + ".pdf")
            # A large PDF can be missing exactly the pages named by the
            # guide. Inspect the emitted labels here and the destinations on site.
            raw = pdf.read_bytes()
            require(raw.startswith(b"%PDF-") and raw.rstrip().endswith(b"%%EOF"), "bad PDF")
            aux = (Path(td) / (paper.stem + ".aux")).read_text()
            emitted = set(re.findall(r"(?m)^\\newlabel\{([^{}]+)\}", aux))
            missing = (dag["nodes"].keys() | dag["open"].keys()) - emitted
            require(not missing, f"Registered claims missing from compiled paper: {sorted(missing)}")
            site = ROOT / "_site"
            site.mkdir(exist_ok=True)
            shutil.copyfile(pdf, site / pdf.name)
            print("LTX-4 PASS: compiled PDF, no overfull boxes or unresolved references in log.")


if __name__ == "__main__":
    main()
