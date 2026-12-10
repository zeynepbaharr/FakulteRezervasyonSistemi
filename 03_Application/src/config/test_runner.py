"""Optional machine-readable results alongside Django's unchanged text output."""
import json
import os
import time
import unittest
from pathlib import Path

from django.test.runner import DiscoverRunner


class EvidenceResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.records = {}

    def startTest(self, test):
        self.started = time.monotonic()
        super().startTest(test)

    def record(self, test, status, detail=""):
        self.records[test.id()] = {"test": test.id(), "status": status, "detail": detail,
                                  "seconds": round(time.monotonic() - self.started, 4)}

    def addSuccess(self, test):
        super().addSuccess(test)
        self.record(test, "Pass")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.record(test, "Fail", str(err[1]))

    def addError(self, test, err):
        super().addError(test, err)
        self.record(test, "Error", str(err[1]))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.record(test, "Skipped", reason)

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err:
            self.record(test, "Fail", str(err[1]))


class EvidenceRunner(DiscoverRunner):
    def get_resultclass(self):
        return EvidenceResult

    def run_suite(self, suite, **kwargs):
        result = super().run_suite(suite, **kwargs)
        output = os.environ.get("TEST_EVIDENCE_PATH")
        if output:
            Path(output).parent.mkdir(parents=True, exist_ok=True)
            Path(output).write_text(json.dumps({
                "tests_run": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
                "skipped": len(result.skipped), "results": list(result.records.values()),
            }, ensure_ascii=False, indent=2), encoding="utf-8")
        return result
