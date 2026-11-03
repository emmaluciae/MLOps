
from datetime import timedelta

from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float64, String

# Entity shared by both feature versions
athlete = Entity(
    name="athlete_id",
    join_keys=["athlete_id"],
    description="Synthetic identifier for each cleaned athlete record",
)

# Feature sources
source_v1 = FileSource(
    name="athlete_source_v1",
    path="../data/features/athlete_features_v1.parquet",
    timestamp_field="event_timestamp",
)

source_v2 = FileSource(
    name="athlete_source_v2",
    path="../data/features/athlete_features_v2.parquet",
    timestamp_field="event_timestamp",
)

# Version 1: Baseline features
athlete_features_v1 = FeatureView(
    name="athlete_features_v1",
    entities=[athlete],
    ttl=timedelta(days=3650),
    schema=[
        Field(name="age", dtype=Float64),
        Field(name="height", dtype=Float64),
        Field(name="weight", dtype=Float64),
        Field(name="gender", dtype=String),
    ],
    source=source_v1,
    online=True,
)

# Version 2: Engineered features
athlete_features_v2 = FeatureView(
    name="athlete_features_v2",
    entities=[athlete],
    ttl=timedelta(days=3650),
    schema=[
        Field(name="age", dtype=Float64),
        Field(name="height", dtype=Float64),
        Field(name="weight", dtype=Float64),
        Field(name="gender", dtype=String),
        Field(name="bmi", dtype=Float64),
        Field(name="age_squared", dtype=Float64),
        Field(name="weight_height", dtype=Float64),
    ],
    source=source_v2,
    online=True,
)
