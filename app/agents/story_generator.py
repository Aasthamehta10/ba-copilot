from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from app.retrieval.vectorstore import get_all_chunks

load_dotenv()


class UserStory(BaseModel):
    requirement_id: str  # e.g. BR-03
    story: str  # "As a ..., I want ..., so that ..."
    acceptance_criteria: list[str]  # one testable condition each
    source: str  # which document it came from


class StoryReport(BaseModel):
    stories: list[UserStory]


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).with_structured_output(StoryReport)

PROMPT = """You are a senior business analyst writing user stories.
For EACH numbered requirement (like BR-01, BR-02) in the document below, write
one user story in the form "As a <user>, I want <goal>, so that <benefit>".
You must return one story for every requirement, BR-01 through BR-08. Do not stop after the first one.
Then write 2 to 4 acceptance criteria in Given/When/Then form. Each criterion
must be one testable condition that either passes or fails.
Use only facts stated in the requirement. Do not invent numbers or rules.
If a case is not covered by the requirement text, do not write a criterion for it.
Mark boundary cases that the requirement leaves ambiguous by starting that
criterion with "[Clarify]".
Set requirement_id to the requirement's number and source to the document name.

Document:
{context}
"""


def generate_stories(document: str = "new_loan_brd.txt") -> StoryReport:
    chunks = [c for c in get_all_chunks() if c["source"] == document]
    context = "\n\n".join(c["text"] for c in chunks)
    return llm.invoke(PROMPT.format(context=context))