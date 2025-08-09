from zenml.client import Client
from tabulate import tabulate

client = Client()
pipelines = client.list_pipelines()
runs = client.list_pipeline_runs()

if __name__ == "__main__":
    pipeline_table = [(p.id, p.name, p.created) for p in pipelines]
    print(tabulate(pipeline_table, headers=["ID", "Name", "Created"]))
    # for idx, p in enumerate(pipelines, start=1):
    #     print(f"{idx}. ID: {p.id}, Name: {p.name}, Created: {p.created}\n")

    print(f"\n\n")
    run_table = [(run.id, run.name, run.status) for run in runs]
    print(tabulate(run_table, headers=["ID", "Name", "Status"]))