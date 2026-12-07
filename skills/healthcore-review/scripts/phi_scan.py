"""
phi_scan.py — Escáner de PHI para HealthCore

Busca patrones de Protected Health Information en un diff o archivo.
Útil como apoyo a la skill healthcore-review.

Uso:
    python phi_scan.py <archivo>
    python phi_scan.py --diff <diff_file>
"""

import re
import sys
from pathlib import Path

# Patrones de PHI a detectar
PHI_PATTERNS = [
    (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "SSN (Social Security Number)"),
    (re.compile(r"\b\d{3}\s\d{3}\s\d{4}\b"), "NHS number (UK)"),
    (re.compile(r"\b[A-Z][a-z]+ [A-Z][a-z]+.*(?:SSN|ssn|social|patient)\b"), "Posible nombre + PHI context"),
    (re.compile(r"(?:ssn|social security|nhs number|patient\s+name)\s*[:=]\s*.+", re.IGNORECASE), "Etiqueta PHI explícita"),
]

# Patrones de ID válidos de HealthCore (NO son PHI)
HC_ID_PATTERNS = [
    re.compile(r"\bHC-P-[A-Z0-9]{8}\b"),
    re.compile(r"\bHC-C-[A-Z0-9]{4}\b"),
    re.compile(r"\bHC-A-[A-Z0-9]{8}\b"),
]


def scan_file(filepath: str) -> list[dict]:
    """Escanea un archivo en busca de posibles PHI."""
    findings = []
    path = Path(filepath)
    if not path.exists():
        return [{"error": f"Archivo no encontrado: {filepath}"}]

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for lineno, line in enumerate(f, 1):
            # Saltar líneas que solo contienen IDs válidos de HealthCore
            stripped = line.strip()
            if all(p.fullmatch(stripped) for p in HC_ID_PATTERNS if p.fullmatch(stripped)):
                continue

            for pattern, label in PHI_PATTERNS:
                match = pattern.search(line)
                if match:
                    findings.append({
                        "line": lineno,
                        "pattern": label,
                        "match": match.group(),
                        "context": line.strip()[:120],
                    })
    return findings


def main():
    if len(sys.argv) < 2:
        print("Uso: python phi_scan.py <archivo>")
        print("      python phi_scan.py --diff <diff_file>")
        sys.exit(1)

    target = sys.argv[1]
    if target == "--diff" and len(sys.argv) > 2:
        target = sys.argv[2]

    findings = scan_file(target)

    if not findings:
        print("✅ No se detectaron posibles PHI.")
        sys.exit(0)

    print("❌ Posibles PHI detectados:")
    for f in findings:
        if "error" in f:
            print(f"  Error: {f['error']}")
        else:
            print(f"  Línea {f['line']}: [{f['pattern']}]")
            print(f"    → {f['context']}")
    sys.exit(1)


if __name__ == "__main__":
    main()