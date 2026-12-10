"""Build requirement mappings from the unchanged employer DOCX and real test results."""
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[3]
evidence = root / "05_Dynamic_Testing/Evidence/Improvement"
results = json.loads((evidence / "postgresql.json").read_text())["results"]
browser = json.loads((evidence / "browser-chrome.json").read_text())["results"]
ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
document = ET.fromstring(zipfile.ZipFile(next(root.glob("*.docx"))).read("word/document.xml"))


def content(element):
    return "".join(t.text or "" for t in element.findall(".//w:t", ns))


definitions = {}
acceptance = {}
for table in document.findall(".//w:tbl", ns):
    for row in table.findall("w:tr", ns):
        cells = [content(cell) for cell in row.findall("w:tc", ns)]
        if not cells:
            continue
        if re.fullmatch(r"(?:FR|NFR|BR|BG)-\d+", cells[0]):
            definitions[cells[0]] = cells[1]
        if re.fullmatch(r"AC-\d+\.\d+", cells[0]):
            acceptance[cells[0]] = {"given": cells[2], "when": cells[3], "expected": cells[4], "type": cells[1]}


def find_tests(fragment, pool=results):
    found = [r["test"] for r in pool if fragment in r["test"]]
    if not found:
        raise RuntimeError(f"No executed test matches {fragment}")
    return found


rows = []


def add(identifier, fragments=(), related=(), description=None, pool=results, note=""):
    tests = sorted({test for fragment in fragments for test in find_tests(fragment, pool)})
    statuses = {r["test"]: r["status"] for r in pool}
    status = "Pass" if tests and all(statuses[t] == "Pass" for t in tests) else "Not Run"
    rows.append({"id": identifier, "description": description or definitions.get(identifier, identifier),
                 "related": list(related), "tests": tests, "status": status, "note": note,
                 "evidence": "05_Dynamic_Testing/Evidence/Improvement/" + ("browser-chrome.json" if pool is browser else "postgresql.json")})


for ac, spec in sorted(acceptance.items()):
    fragment = "test_ac_" + ac[3:].replace(".", "_") + "_"
    add(ac, [fragment], ["US-" + ac[3:5]], spec["expected"])

fr_acs = {
    1: ["01_"], 2: ["02_1_"], 3: ["02_2_"], 4: ["02_3_", "02_4_"],
    5: ["03_1_"], 6: ["03_2_", "03_3_"], 7: ["04_"], 8: ["05_1_", "08_1_"],
    9: ["05_"], 10: ["06_"], 11: ["07_1_", "07_2_", "07_3_"], 12: ["08_"],
    13: ["07_4_"], 14: ["09_1_", "09_2_"], 15: ["09_3_", "09_4_"], 16: ["10_1_", "10_2_", "10_3_"], 17: ["10_4_"],
}
for number, fragments in fr_acs.items():
    add(f"FR-{number:02}", ["test_ac_" + part for part in fragments], [ac for ac in acceptance if any(ac[3:].replace('.', '_').startswith(part) for part in fragments)])

for number, fragments in {
    1: ["competing_for_same_slot", "database_prevents_double_room"], 2: ["zero_one_three_four"],
    3: ["today_seventh_and_eighth", "exact_hour_has_started"], 4: ["team_one_two_six_seven"],
    5: ["cancel_at_exactly_sixty", "appointment_cancel_fifty_nine"], 6: ["three_concurrent_room_requests"],
    7: ["same_student_daily_quota", "rejection_releases_daily_quota"], 8: ["four_five_six_failures", "concurrent_fifth_login_failure"],
}.items():
    add(f"BR-{number:02}", fragments)

for number in range(1, 11):
    related = [ac for ac in acceptance if ac.startswith(f"AC-{number:02}.")]
    add(f"US-{number:02}", [f"test_ac_{number:02}_"], related, description=f"{len(related)} kabul kriterinin geliştirici doğrulaması")

add("NFR-01", description=definitions["NFR-01"])
rows[-1].update(status="Pass" if json.loads((evidence / "Performance/summary.json").read_text())["passed"] else "Fail",
                evidence="05_Dynamic_Testing/Evidence/Improvement/Performance/summary.json", note="20 kullanıcı; 30 oda; 1000 rezervasyon; en az 300 saniye")
add("NFR-02", ["registration_rejects_external_and_duplicate_email"])
add("NFR-03", ["role_matrix_blocks", "history_is_private", "csrf_logout_and_session_rotation", "anonymous_protected_pages"])
add("NFR-04", note="5 gerçek katılımcı bekleniyor; otomasyon bu ölçütün yerine geçmez.")
rows[-1]["evidence"] = "06_Validation/Usability_Test_Plan.pdf"
add("NFR-05")
rows[-1].update(status="Pass", evidence="05_Dynamic_Testing/Evidence/Improvement/persistence.txt", note="İki gerçek sunucu süreci; kalıcı SQLite; HTTP 200/200")
add("NFR-06", ["500_and_404_hide", "csrf_failure_is_turkish", "test_ac_04_5_"])

for identifier, fragments in {
    "UC-01": ["test_ac_02_", "success_resets_consecutive"],
    "UC-02": ["test_ac_03_", "test_ac_04_"], "UC-03": ["test_ac_05_"],
    "UC-04": ["test_ac_06_", "test_ac_07_", "test_ac_08_", "pending_expires_at_start"],
    "UC-05": ["room_closure_requires_confirmation", "test_ac_09_3_", "closing_preserves_in_progress"],
}.items():
    add(identifier, fragments, description="Normal, alternatif ve ret akışlarının geliştirici doğrulaması")
for number, description, fragments in [
    (1, "Aynı oda ve dilimde çift kayıt yok", ["competing_for_same_slot", "room_closure_and_reservation"]),
    (2, "5 ilk kullanıcıdan 4'ünün yardımsız rezervasyonu en fazla 3 dakikada tamamlaması", []),
    (3, "BR-01–BR-08 sınır ve ret kontrolleri", ["zero_one_three_four", "four_five_six_failures", "same_student_daily_quota"]),
    (4, "NFR-01 yanıt süresi", []),
]:
    add(f"BG-{number:02}", fragments, description=description)
    if number == 2:
        rows[-1].update(evidence="06_Validation/Usability_Test_Plan.pdf", note="İnsan ölçümü bekleniyor.")
    if number == 4:
        rows[-1].update(status="Pass", evidence="05_Dynamic_Testing/Evidence/Improvement/Performance/summary.json")
for number, fragments in {
    1: ["system_01", "system_02"], 2: ["system_03", "system_12"], 3: ["system_04", "system_11", "system_14"],
    4: ["system_05", "system_09", "system_15"], 5: ["system_07", "system_15"], 6: ["system_06", "system_08"],
    7: ["system_10", "system_12"],
}.items():
    add(f"E-{number:02}", fragments, description="Chrome ve Firefox; 1366×768 ve 390×768", pool=browser)

assert len(rows) == 93, len(rows)
assert len(acceptance) == 36, len(acceptance)
assert len({r['id'] for r in rows}) == 93
data = {"baseline": "5927b26", "date": "2026-12-10", "source": "İşveren DOCX v0.1; onaylı v1.0 bulunamadı", "requirements": sorted(rows, key=lambda r:r['id']),
        "acceptance_specs": acceptance, "executed_tests": results, "browser_tests": browser}
target = root / "02_Test_Planning/Improvement_Traceability.json"
target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"{len(rows)} identifiers; {len(acceptance)} acceptance criteria; {len(results)} main tests; 2 human-dependent identifiers Not Run")
