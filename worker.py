import asyncio
from temporalio.client import Client
from temporalio.worker import Worker

# Import our workflow and activities
from workflow import ContentAgentWorkflow
from activities import research_topic, write_post, review_post

async def main():
    # Create client connected to local Temporal server
    client = await Client.connect("localhost:7233")

    # Create worker
    worker = Worker(
        client,
        task_queue="content-agent-queue",
        workflows=[ContentAgentWorkflow],
        activities=[research_topic, write_post, review_post],
    )
    
    print("Worker started. Listening for tasks on 'content-agent-queue'...")
    await worker.run()

if __name__ == "__main__":
    asyncio.run(main())
