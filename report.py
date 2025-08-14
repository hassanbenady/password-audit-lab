import datetime
from crackers import verif_type
from pathlib import Path


def generate_report(passwords_to_crack, cracked, password):
    lines = []
    lines.append("# Password Audit Report\n")
    lines.append(f"**Date Generated:** {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC\n")
    lines.append("---\n")
    lines.append("## Executive Summary\n")
    lines.append("This report summarizes the results of a password hash audit performed on the provided dataset. "
                "The objective was to identify weak or compromised passwords by attempting to match them against a supplied wordlist.\n")
    lines.append("The findings highlight potential security risks and provide actionable recommendations to strengthen password policies.\n")

    # Stats
    total = len(passwords_to_crack)
    totale_cracked = len(cracked)
    lines.append("---\n")
    lines.append("## Audit Statistics\n")
    lines.append(f"- **Total Hashes Analyzed:** {total}\n")
    lines.append(f"- **Successfully Cracked Hashes:** {len(password)-1}\n")
    lines.append(f"- **Crack Success Rate:** { ((len(password)-1)/total*100):.2f}%\n")

    # Table of details
    lines.append("\n---\n")
    lines.append("## Detailed Findings\n")
    lines.append("| Hash | Algorithm | Cracked? | Plaintext Password |\n")
    lines.append("|------|-----------|----------|--------------------|\n")
    for i in range(len(passwords_to_crack)):
        algo = verif_type(passwords_to_crack[i])
        if passwords_to_crack[i] in cracked:
            x = cracked.index(passwords_to_crack[i])
            lines.append(f"| `{passwords_to_crack[i]}` | {algo} | ✅ Yes | `{password[x]}` |\n")
        else:
            lines.append(f"| `{passwords_to_crack[i]}` | {algo} | ❌ No | - |\n")

    # Recommendations
    lines.append("\n---\n")
    lines.append("## Security Recommendations\n")
    lines.append("The following recommendations are provided to mitigate risks associated with weak or compromised passwords:\n")
    lines.append("- Maintain a `hashes.txt` file containing one hash per line, ensuring a secure and consistent format.\n")
    lines.append("- Enforce a minimum password length of at least 12 characters, including uppercase, lowercase, numbers, and symbols.\n")
    lines.append("- Prohibit the use of weak, common, or previously compromised passwords.\n")
    lines.append("- Implement password history policies to prevent reuse across accounts or systems.\n")
    lines.append("- Regularly audit stored password hashes for weak or compromised credentials.\n")
    lines.append("- Migrate to stronger hashing algorithms such as bcrypt, scrypt, or Argon2 with proper salting.\n")

    lines.append("\n---\n")
    lines.append("## Version\n")
    lines.append("Audit Script Version: **0.01**\n")


    reports_folder = Path("reports")
    reports_folder.mkdir(parents=True, exist_ok=True)
    md_path = reports_folder / "report.md"
    txt_path = reports_folder / "report.txt"

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    with open(txt_path,"w", encoding="utf-8") as f1:
        f1.write("\n".join(lines))
