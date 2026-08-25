import pytest
from pattern_detector.domain.value_objects import (
    PatternCategory,
    PatternType,
    Confidence,
    ConfidenceLevel,
    SourceLocation,
    EvidenceItem,
)
from pattern_detector.domain.pattern import PATTERN_CATALOG
from pattern_detector.domain.code_model import (
    IdrisData,
    IdrisInterface,
    IdrisImplementation,
    IdrisFunction,
    IdrisFile,
    CodeModel,
)
from pattern_detector.domain.detection import Detection, DetectionReport


def test_confidence_levels():
    c1 = Confidence(0.95)
    assert c1.level == ConfidenceLevel.VERY_HIGH
    assert c1.percentage == 95

    c2 = Confidence(0.75)
    assert c2.level == ConfidenceLevel.HIGH

    c3 = Confidence(0.60)
    assert c3.level == ConfidenceLevel.MEDIUM

    c4 = Confidence(0.30)
    assert c4.level == ConfidenceLevel.LOW


def test_pattern_catalog():
    assert len(PATTERN_CATALOG) == 34
    for p_type in PatternType:
        assert p_type in PATTERN_CATALOG
        meta = PATTERN_CATALOG[p_type]
        assert meta.default_weight > 0.5
        assert len(meta.description) > 10


def test_code_model_indexing():
    model = CodeModel()
    d1 = IdrisData(name="Vect", type_params="Nat -> Type -> Type", line_number=10)
    iface1 = IdrisInterface(name="Eq", type_params="a", line_number=20)
    fn1 = IdrisFunction(name="append", type_signature="Vect n a -> Vect m a -> Vect (n + m) a", line_number=30)

    f = IdrisFile(
        file_path="Data/Vect.idr",
        raw_content="",
        module_name="Data.Vect",
        data_types=[d1],
        interfaces=[iface1],
        functions=[fn1],
    )
    model.add_file(f)

    assert model.get_data("Vect") == d1
    assert model.get_interface("Eq") == iface1
    assert model.get_function("append") == fn1
    assert model.get_data("nonexistent") is None


def test_detection_report_serialization():
    loc = SourceLocation("Main.idr", 15, 1)
    ev = EvidenceItem("RULE_TEST", 0.95, "Test description", loc)
    d = Detection(
        pattern_type=PatternType.DEPENDENT_TYPE_FAMILY,
        target_name="Vect",
        location=loc,
        confidence=Confidence(0.95),
        evidence=[ev],
    )

    report = DetectionReport(
        target_path="src/",
        scanned_files_count=1,
        execution_time_seconds=0.012,
        detections=[d],
    )

    assert report.total_detections == 1
    assert report.category_counts[PatternCategory.IDRIS2_IDIOMATIC.value] == 1
    d_dict = d.to_dict()
    assert d_dict["pattern_type"] == "dependent_type_family"
    assert d_dict["confidence"]["percentage"] == 95
