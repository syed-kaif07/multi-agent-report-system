#!/usr/bin/env python
import sys
import warnings
from datetime import datetime
from research_and_blog_crew.crew import ResearchAndBlogCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

from research_and_blog_crew.crew import ResearchAndBlogCrew


def run(topic):

    inputs = {
        "topic": topic
    }

    crew = ResearchAndBlogCrew().crew()

    result = crew.kickoff(inputs=inputs)

    return result

