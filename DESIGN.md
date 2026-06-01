# Store Intelligence System - Design Document

## 1. Overview

The Store Intelligence System processes CCTV footage and retail transaction data to generate business insights such as:

* Visitor Counting
* Zone Analytics
* Dwell Time Tracking
* Conversion Funnel Analysis
* Revenue Analytics
* Heatmap Generation
* Operational Anomaly Detection

The system follows an event-driven architecture where video observations are converted into structured business events and later aggregated through analytics APIs.

---

## 2. System Objectives

The primary objectives are:

* Track customer movement inside stores
* Measure engagement across store zones
* Estimate conversion rates
* Correlate customer activity with purchases
* Detect operational issues
* Provide analytics through REST APIs

---

## 3. High-Level Architecture

```text
CCTV Video
    │
    ▼
YOLO Person Detection
    │
    ▼
ByteTrack Multi-Object Tracking
    │
    ▼
Event Generation
    │
    ▼
events.jsonl
    │
    ▼
FastAPI Ingestion Layer
    │
    ▼
SQLite Database
    │
 ┌──┼─────────┬───────────┐
 ▼  ▼         ▼           ▼
Metrics    Funnel    Heatmap    Anomalies
API        API       API        API
```

---

## 4. Detection Layer

### Purpose

Detect human subjects from CCTV footage.

### Technology

* YOLO (Ultralytics)

### Responsibilities

* Detect people in video frames
* Filter low-confidence detections
* Generate bounding boxes

### Output Example

```json
{
  "bbox": [100, 200, 250, 500],
  "confidence": 0.91
}
```

---

## 5. Tracking Layer

### Purpose

Maintain visitor identity across frames.

### Technology

* ByteTrack

### Responsibilities

* Assign track IDs
* Handle short-term occlusions
* Reduce duplicate counting

### Output Example

```json
{
  "track_id": 17
}
```

---

## 6. Event Generation Layer

Tracking results are converted into business events.

### Supported Events

* ENTRY
* EXIT
* ZONE_ENTER
* ZONE_EXIT
* ZONE_DWELL
* BILLING_QUEUE_JOIN
* BILLING_QUEUE_ABANDON
* REENTRY

### Example Event

```json
{
  "visitor_id": "VIS_123",
  "event_type": "ZONE_ENTER",
  "zone_id": "MAKEUP"
}
```

---

## 7. Event Storage

### Database

SQLite

### Event Table

Stores:

* Event ID
* Store ID
* Visitor ID
* Timestamp
* Event Type
* Zone ID
* Confidence Score

### Benefits

* Lightweight
* Zero external dependencies
* Easy local deployment

---

## 8. Transaction Layer

Retail transaction data is loaded separately and linked to analytics.

### Stored Fields

* Invoice Number
* Store ID
* Order Date
* GMV
* NMV
* Product Name
* Brand Name

### Purpose

Enable:

* Revenue Analytics
* Conversion Tracking
* Basket Analysis

---

## 9. Analytics Layer

### Metrics API

Provides:

* Unique Visitors
* Transactions
* Revenue
* Conversion Rate
* Average Dwell Time

---

### Funnel API

Customer journey representation:

```text
Visitors
   ↓
Zone Visits
   ↓
Billing Queue
   ↓
Purchases
```

---

### Heatmap API

Aggregates:

* Zone Visits
* Zone Dwell Time
* Engagement Scores

Example:

```json
{
  "zone": "MAKEUP",
  "visit_count": 537
}
```

---

### Anomaly Detection API

Current rules:

* Queue Spike Detection
* Low Conversion Detection
* High Dwell Time Detection

Example:

```json
{
  "type": "QUEUE_SPIKE",
  "severity": "WARN"
}
```

---

## 10. API Layer

The analytics layer is exposed through FastAPI.

### Available Endpoints

```http
POST /events/ingest

GET /stores/{store_id}/metrics

GET /stores/{store_id}/funnel

GET /stores/{store_id}/heatmap

GET /stores/{store_id}/anomalies

GET /health
```

Swagger documentation is automatically available at:

```text
/docs
```

---

## 11. Scalability Considerations

Future improvements include:

* PostgreSQL backend
* Kafka-based event streaming
* Redis caching
* Multi-camera synchronization
* Real-time dashboards
* Cloud deployment

---

## 12. Assumptions

The current implementation assumes:

* Single-store deployment
* Fixed camera placement
* Indoor retail environment
* Person-only detection
* Approximate zone boundaries

---
## 13. AI-Assisted Decisions

During development, AI assistance was used for:

### Architecture Planning

AI was used to evaluate different system architectures and compare:

- Monolithic analytics pipeline
- Event-driven architecture
- Stream processing approaches

The event-driven design was selected because it separates:

- Detection
- Tracking
- Event Generation
- Analytics

making the system easier to extend.

---

### Technology Evaluation

AI-assisted comparisons were used when selecting:

- YOLO vs SSD vs Faster-RCNN
- ByteTrack vs DeepSORT
- FastAPI vs Flask

The final choices prioritized:

- Simplicity
- Real-time performance
- Ease of deployment

---

### Schema Design

AI assistance was used to validate:

- Event schema
- Analytics API structure
- Database table design

before implementation.

---

### Code Generation Assistance

AI-generated boilerplate accelerated development for:

- API scaffolding
- Database models
- Event serialization
- Docker configuration

All generated code was reviewed and modified before use.
---

## 14. Conclusion

The system separates video processing, event generation, storage, and analytics into independent layers. This architecture improves maintainability and provides a foundation for future real-time retail intelligence solutions.
