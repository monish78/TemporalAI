from datetime import timedelta
from temporalio import workflow
from typing import List

# Import our activities
with workflow.unsafe.imports_passed_through():
    from activities import research_topic, write_post, review_post

@workflow.defn
class ContentAgentWorkflow:
    @workflow.run
    async def run(self, topic: str) -> dict:
        # Step 1: Research
        research = await workflow.execute_activity(
            research_topic,
            topic,
            start_to_close_timeout=timedelta(minutes=5)
        )
        
        # Step 2 & 3: Iterative Writing/Review loop
        current_post = ""
        current_score = 0
        iterations = 0
        max_iterations = 3
        history = []

        while current_score < 8 and iterations < max_iterations:
            iterations += 1
            
            # Write (or rewrite if score was low)
            current_post = await workflow.execute_activity(
                write_post,
                f"Topic Data: {research}\nPrevious Feedback: {history[-1]['feedback'] if history else 'None'}",
                start_to_close_timeout=timedelta(minutes=5)
            )
            
            # Review
            review_result = await workflow.execute_activity(
                review_post,
                current_post,
                start_to_close_timeout=timedelta(minutes=5)
            )
            
            current_score = review_result.get("score", 0)
            history.append(review_result)
            
            workflow.logger.info(f"Iteration {iterations}: Score {current_score}")

        return {
            "topic": topic,
            "final_post": current_post,
            "iterations": iterations,
            "review_history": history
        }
