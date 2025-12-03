from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()
# First initialize LangDB before defining any agents
from vllora.openai import init
init()

import asyncio

from agents import set_tracing_export_api_key, Agent, Runner, trace
from agents.models._openai_shared import set_use_responses_by_default

# Use Chat Completions API instead of Responses API
set_use_responses_by_default(False)

# set_tracing_export_api_key(os.getenv("OPENAI_API_KEY"))

"""
This example demonstrates a 5-level nested agent hierarchy.
Each level of agent calls the next level down, creating a deep nested structure.

Level 1 (User) -> Level 2 (Research Coordinator) -> Level 3 (Topic Analyzers)
    -> Level 4 (Data Gatherers) -> Level 5 (Fact Verifiers)

This pattern is useful for complex workflows where each layer adds specialization
and refinement to the task.
"""

# Level 5: Fact Verifiers - The deepest level agents that verify individual facts
fact_verifier_science = Agent(
    name="fact_verifier_science",
    instructions=(
        "You are a science fact verifier. When given a scientific claim, "
        "you provide a confidence score (0-100%) and a brief explanation of why "
        "the fact is correct or needs correction. Be concise and accurate."
    ),
    handoff_description="Verifies scientific facts and provides confidence scores",
)

fact_verifier_history = Agent(
    name="fact_verifier_history",
    instructions=(
        "You are a history fact verifier. When given a historical claim, "
        "you provide a confidence score (0-100%) and a brief explanation of why "
        "the fact is correct or needs correction. Be concise and accurate."
    ),
    handoff_description="Verifies historical facts and provides confidence scores",
)

fact_verifier_technology = Agent(
    name="fact_verifier_technology",
    instructions=(
        "You are a technology fact verifier. When given a tech-related claim, "
        "you provide a confidence score (0-100%) and a brief explanation of why "
        "the fact is correct or needs correction. Be concise and accurate."
    ),
    handoff_description="Verifies technology facts and provides confidence scores",
)

# Level 4: Data Gatherers - Use fact verifiers to collect and verify information
data_gatherer_science = Agent(
    name="data_gatherer_science",
    instructions=(
        "You gather scientific data on a given topic. For each key fact you mention, "
        "use the fact verifier tool to verify it. Provide 2-3 key facts with their "
        "verification results."
    ),
    handoff_description="Gathers and verifies scientific data",
    tools=[
        fact_verifier_science.as_tool(
            tool_name="verify_science_fact",
            tool_description="Verify a scientific fact and get a confidence score",
        ),
    ],
)

data_gatherer_history = Agent(
    name="data_gatherer_history",
    instructions=(
        "You gather historical data on a given topic. For each key fact you mention, "
        "use the fact verifier tool to verify it. Provide 2-3 key facts with their "
        "verification results."
    ),
    handoff_description="Gathers and verifies historical data",
    tools=[
        fact_verifier_history.as_tool(
            tool_name="verify_history_fact",
            tool_description="Verify a historical fact and get a confidence score",
        ),
    ],
)

data_gatherer_technology = Agent(
    name="data_gatherer_technology",
    instructions=(
        "You gather technology data on a given topic. For each key fact you mention, "
        "use the fact verifier tool to verify it. Provide 2-3 key facts with their "
        "verification results."
    ),
    handoff_description="Gathers and verifies technology data",
    tools=[
        fact_verifier_technology.as_tool(
            tool_name="verify_tech_fact",
            tool_description="Verify a technology fact and get a confidence score",
        ),
    ],
)

# Level 3: Topic Analyzers - Coordinate data gathering for specific topics
topic_analyzer_science = Agent(
    name="topic_analyzer_science",
    instructions=(
        "You analyze scientific topics. Use the data gatherer to collect verified information. "
        "Synthesize the gathered data into a coherent analysis. Always call the data gatherer tool."
    ),
    handoff_description="Analyzes scientific topics using verified data",
    tools=[
        data_gatherer_science.as_tool(
            tool_name="gather_science_data",
            tool_description="Gather and verify scientific data for the topic",
        ),
    ],
)

topic_analyzer_history = Agent(
    name="topic_analyzer_history",
    instructions=(
        "You analyze historical topics. Use the data gatherer to collect verified information. "
        "Synthesize the gathered data into a coherent analysis. Always call the data gatherer tool."
    ),
    handoff_description="Analyzes historical topics using verified data",
    tools=[
        data_gatherer_history.as_tool(
            tool_name="gather_history_data",
            tool_description="Gather and verify historical data for the topic",
        ),
    ],
)

topic_analyzer_technology = Agent(
    name="topic_analyzer_technology",
    instructions=(
        "You analyze technology topics. Use the data gatherer to collect verified information. "
        "Synthesize the gathered data into a coherent analysis. Always call the data gatherer tool."
    ),
    handoff_description="Analyzes technology topics using verified data",
    tools=[
        data_gatherer_technology.as_tool(
            tool_name="gather_tech_data",
            tool_description="Gather and verify technology data for the topic",
        ),
    ],
)

# Level 2: Research Coordinator - Coordinates multiple topic analyzers
research_coordinator = Agent(
    name="research_coordinator",
    instructions=(
        "You are a research coordinator. Based on the user's query, determine which topics "
        "(science, history, or technology) are relevant and use the appropriate topic analyzer tools. "
        "You may use multiple analyzers if the query spans multiple domains. "
        "Always use at least one tool to analyze the topic. "
        "After gathering all the analysis, synthesize the results into a clear, comprehensive "
        "final answer for the user. Structure the response with clear sections and "
        "highlight key findings from each domain that was analyzed."
    ),
    handoff_description="Coordinates research across multiple domains",
    tools=[
        topic_analyzer_science.as_tool(
            tool_name="analyze_science_topic",
            tool_description="Analyze the scientific aspects of the query",
        ),
        topic_analyzer_history.as_tool(
            tool_name="analyze_history_topic",
            tool_description="Analyze the historical aspects of the query",
        ),
        topic_analyzer_technology.as_tool(
            tool_name="analyze_tech_topic",
            tool_description="Analyze the technological aspects of the query",
        ),
    ],
)


async def main():
    
    print("5-Level Nested Agent Example")
    print("=" * 50)
    print("This example demonstrates deep agent nesting with a SINGLE Runner.run() call:")
    print("  Level 1: Research Coordinator (entry point)")
    print("  Level 2: Topic Analyzers (Science/History/Technology)")
    print("  Level 3: Data Gatherers")
    print("  Level 4: Fact Verifiers")
    print("=" * 50)
    print()

    query = input(
        "Enter your research query (e.g., 'Evolution of computers' or 'Space exploration history'): "
    )

    # Run the entire 5-level nested orchestration with a single Runner.run() call
    print("\nProcessing query through 5 levels of nested agents...")
    with trace("5-Level Nested Agent Orchestration"):
        result = await Runner.run(research_coordinator, query)

    print("\n" + "=" * 50)
    print("FINAL RESPONSE (from single Runner.run() call)")
    print("=" * 50)
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
