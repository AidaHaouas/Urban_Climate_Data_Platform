from google.cloud import bigquery, storage

# Test BigQuery
bq_client = bigquery.Client()
print(f"✅ BigQuery connecté — projet : {bq_client.project}")

# Test GCS
gcs_client = storage.Client()
print(f"✅ GCS connecté — projet : {gcs_client.project}")
