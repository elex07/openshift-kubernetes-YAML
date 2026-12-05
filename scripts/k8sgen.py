#!/usr/bin/env python3
import argparse
import re
import subprocess
import sys
from pathlib import Path
from google import genai
from google.genai import types

SYSTEM_INSTRUCTION = """You are a senior Kubernetes and OpenShift platform engineer.
Rules:
- Output ONLY valid Kubernetes or OpenShift YAML manifest(s).
- Do not include markdown fences (```) or explanatory prose.
- Use current, valid apiVersion values (e.g., apps/v1, v1, networking.k8s.io/v1, route.openshift.io/v1, security.openshift.io/v1, build.openshift.io/v1, image.openshift.io/v1, policy/v1, autoscaling/v2, scheduling.k8s.io/v1).
- Include clean metadata (name, labels) and realistic production-grade defaults.
- Follow standard 2-space YAML indentation.
"""

def strip_fences(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:ya?ml)?\s*\n", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\n```\s*$", "", cleaned)
    return cleaned.strip() + "\n"

def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Kubernetes/OpenShift YAML from a prompt.")
    parser.add_argument("prompt", nargs="?", help="Manifest description (or pass via stdin)")
    parser.add_argument("-o", "--out", default="manifest.yaml", help="Output .yaml file path")
    parser.add_argument("-m", "--model", default="gemini-3.5-flash-lite", help="Gemini model name")
    parser.add_argument("--validate", action="store_true", help="Run kubectl dry-run validation if kubectl is available")
    args = parser.parse_args()

    prompt = args.prompt if args.prompt else sys.stdin.read().strip()
    if not prompt:
        print("Error: provide a prompt argument or pipe text via stdin.", file=sys.stderr)
        return 1

    client = genai.Client()
    response = client.models.generate_content(
        model=args.model,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.2,
        ),
    )

    if not response.text:
        print("Error: empty response from model.", file=sys.stderr)
        return 1

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(strip_fences(response.text), encoding="utf-8")
    print(f"Wrote {out_path}")

    if args.validate:
        subprocess.run(["kubectl", "apply", "--dry-run=client", "-f", str(out_path)], check=False)

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
