import asyncio
import uuid
from temporalio.client import Client
from workflow import ContentAgentWorkflow

async def main():
    # Connect to client
    client = await Client.connect("localhost:7233")

    topic = "The impact of Artificial Intelligence on software engineering in 2025"
    
    print(f"Starting workflow for topic: '{topic}'...")
    
    # Execute workflow
    handle = await client.start_workflow(
        ContentAgentWorkflow.run,
        topic,
        id=f"agent-workflow-{uuid.uuid4()}",
        task_queue="content-agent-queue",
    )

    print(f"Workflow started. ID: {handle.id}")
    
    # Wait for result
    result = await handle.result()
    
    print("\n--- WORKFLOW COMPLETE ---")
    print(f"Final Score: {result['review_history'][-1]['score']}")
    print(f"Iterations: {result['iterations']}")
    print("\nFinal Content:")
    print("-" * 30)
    print(result['final_post'])
    print("-" * 30)

if __name__ == "__main__":
    asyncio.run(main())
