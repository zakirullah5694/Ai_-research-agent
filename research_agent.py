
from crewai import Agent, Task, Crew, Process, LLM

from search_tool import DuckDuckGoSearchTool


def create_research_report(topic, depth, groq_api_key):

    # Connect Groq LLM
    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=groq_api_key,
        temperature=0.2
    )

    # Create the research agent
    researcher = Agent(

        role="Professional AI Research Analyst",

        goal=(
            "Research the given topic using internet sources "
            "and produce an accurate, detailed, well-structured "
            "research report."
        ),

        backstory=(
            "You are an experienced research analyst. "
            "You investigate topics carefully, collect information "
            "from online sources, analyze findings, and write "
            "professional research reports. You never invent "
            "facts or sources."
        ),

        tools=[DuckDuckGoSearchTool()],

        llm=llm,

        verbose=False,

        allow_delegation=False,

        max_iter=8
    )

    # Define the research task
    research_task = Task(

        description=f"""
        Conduct detailed research on the following topic:

        TOPIC: {topic}

        REPORT DEPTH: {depth}

        Instructions:

        1. Search the internet using the DuckDuckGo search tool.
        2. Use multiple relevant search queries.
        3. Collect information from different sources.
        4. Analyze and organize the collected information.
        5. Avoid unsupported claims and fabricated statistics.
        6. Include source URLs wherever possible.
        7. If information is uncertain, clearly mention it.

        Write the report in professional Markdown format.

        Include these sections:

        # Research Report: {topic}

        ## 1. Executive Summary

        ## 2. Introduction

        ## 3. Background and Overview

        ## 4. Detailed Research Findings

        ## 5. Benefits and Opportunities

        ## 6. Challenges and Limitations

        ## 7. Future Possibilities

        ## 8. Conclusion

        ## 9. References

        The report should match the requested depth:
        {depth}

        Cite information using numbered references such as [1], [2].
        Include the corresponding source URLs in the References section.
        Do not invent references.
        """,

        expected_output=(
            "A complete, professional research report in Markdown "
            "with all requested sections, evidence-based findings, "
            "and a numbered reference list containing source URLs."
        ),

        agent=researcher
    )

    # Create the Crew with one agent
    research_crew = Crew(

        agents=[researcher],

        tasks=[research_task],

        process=Process.sequential,

        verbose=False
    )

    # Start the research
    result = research_crew.kickoff()

    return str(result)
