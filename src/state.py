from langchain.agents import AgentState


class WeddingPlannerState(AgentState):
    origin: str
    destination: str
    guest_count: int
    genre: str