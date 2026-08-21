from AGENTS.resource_agent import run as a1
from AGENTS.emissions_agent import run as a2
from AGENTS.lifecycle_agent import run as a3
from AGENTS.evidence_agent import run as a4
from AGENTS.tradeoff_agent import run as a5
def orchestrate(c): return [a(c) for a in (a1,a2,a3,a4,a5)]