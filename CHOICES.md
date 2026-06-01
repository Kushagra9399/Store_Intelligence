# Engineering Choices and Trade-offs

## 1. Why YOLO8n for Detection?

### Decision

YOLO8n was selected for person detection.

### Advantages

* High inference speed
* Strong detection accuracy
* Widely adopted in industry
* Easy integration with tracking frameworks

### Trade-off

Larger YOLO models improve accuracy but increase computational cost.

For this implementation, real-time performance was prioritized.

---

## 2. Why ByteTrack for Tracking?

### Decision

ByteTrack was selected for multi-object tracking.

### Advantages

* Strong tracking performance
* Handles temporary occlusions
* Simple integration with YOLO
* Maintains visitor identity effectively

### Trade-off

Track fragmentation may occur during:

* Heavy crowding
* Long occlusions
* Rapid motion

---

## 3. Why Event-Based Processing?

### Decision

Video observations are converted into business events.

### Advantages

* Lower storage requirements
* Easier analytics
* Decouples vision and business logic
* Enables scalable aggregation

### Trade-off

Raw frame-level information is not retained.

---

## 4. Why SQLite?

### Decision

SQLite was selected as the primary datastore.

### Advantages

* Lightweight
* Easy setup
* No external infrastructure
* Ideal for prototypes and assignments

### Trade-off

Not suitable for:

* High write throughput
* Distributed deployments
* Large-scale analytics workloads

Production systems should use PostgreSQL.

---

## 5. Why FastAPI?

### Decision

FastAPI was chosen for serving analytics APIs.

### Advantages

* Automatic OpenAPI documentation
* High performance
* Strong typing support
* Minimal boilerplate

### Trade-off

Requires additional deployment and monitoring considerations in production.

---

## 6. Why Rule-Based Anomaly Detection?

### Decision

Business rules were used instead of machine learning models.

### Current Rules

* Queue spike detection
* Low conversion detection
* Excessive dwell time detection

### Advantages

* Explainable
* Easy to tune
* No training data required

### Trade-off

Cannot discover unknown behavioral patterns.

Future versions may incorporate machine learning techniques.

---

## 7. Why JSONL Event Storage?

### Decision

Events are initially generated as JSONL records.

### Advantages

* Human-readable
* Easy debugging
* Stream-friendly format

### Trade-off

Not optimized for large analytical workloads.

Events are subsequently loaded into the database for querying.

---

## 8. Why Manual Zone Definitions?

### Decision

Store zones are represented through predefined boundaries.

### Advantages

* Easy implementation
* No CAD layouts required
* Rapid deployment

### Trade-off

Accuracy depends on camera placement and calibration quality.

---

## 9. Why Avoid Face Recognition?

### Decision

Face recognition was intentionally excluded.

### Advantages

* Privacy-preserving
* Reduced compliance concerns
* Easier deployment

### Trade-off

Cross-camera re-identification accuracy is limited.

---

## 10. Known Limitations

Current limitations include:

* Single-camera optimization
* Approximate visitor re-identification
* Rule-based anomaly detection
* Simplified queue modeling
* SQLite scalability constraints

These limitations were accepted to prioritize simplicity and rapid implementation.

---
## 11. API Design Decision

### Decision

Store identifiers are included in endpoint paths.

Example:

GET /stores/{store_id}/metrics

instead of:

GET /metrics?store_id=ST1008

### Reasoning

Benefits:

- Clear resource ownership
- RESTful URL structure
- Easier future multi-store support
- Consistent endpoint hierarchy

### Trade-off

URLs become longer but remain more expressive and easier to maintain.
---

## 12. Summary

The implementation prioritizes simplicity, explainability, and maintainability while maintaining a clear separation between detection, tracking, event generation, storage, and analytics. The resulting architecture is well-suited for prototyping and can be extended into a production-scale retail intelligence platform.
