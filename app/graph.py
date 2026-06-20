from langgraph.graph import StateGraph, END

from app.state import CareerState

from app.nodes import (
    analyze_skill,
    analyze_interest,
    recommend_career,
    analyze_skill_gap,
    analyze_cv,
    calculate_match_score,
    generate_roadmap
)

builder = StateGraph(CareerState)

builder.add_node("skill", analyze_skill)
builder.add_node("interest", analyze_interest)
builder.add_node("career", recommend_career)
builder.add_node("roadmap", generate_roadmap)
builder.add_node("skill_gap", analyze_skill_gap)
builder.add_node("cv", analyze_cv)
builder.add_node("match", calculate_match_score)

builder.set_entry_point("cv")

builder.add_edge("cv", "skill")
builder.add_edge("skill", "interest")
builder.add_edge("interest", "career")
builder.add_edge("career", "skill_gap")
builder.add_edge("skill_gap", "match")
builder.add_edge("match", "roadmap")
builder.add_edge("roadmap", END)

graph = builder.compile()