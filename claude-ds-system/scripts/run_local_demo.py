from claude_ds_system.agents.personalization_copilot import PersonalizationCopilot, RecommendationRequest


if __name__ == "__main__":
    agent = PersonalizationCopilot(use_neo4j=False)
    result = agent.run(
        RecommendationRequest(
            user_context="User searched for modern oak coffee table and viewed neutral sofas.",
            seed_embedding=[0.01] * 128,
            explain=True,
        )
    )
    print(result["diagnosis"])
