"""Domain contracts: no framework, database or provider SDK dependencies."""
from dataclasses import dataclass
from typing import Any, Mapping, Protocol, TypedDict

CONTRACT_VERSION = 1


class CoachingError(ValueError):
    def __init__(self, code: str, message: str):
        self.code = code
        super().__init__(message)


@dataclass(frozen=True)
class Owner:
    user_id: int

    def __post_init__(self):
        if type(self.user_id) is not int or self.user_id <= 0:
            raise CoachingError('forbidden', 'An authenticated owner is required.')


@dataclass(frozen=True)
class Manifest:
    id: str
    module_version: str
    objectives: tuple[str, ...]
    prescription_schemas: tuple[str, ...]
    assessment_schema: Mapping[str, Any]
    knowledge_version: str
    contract_version: int = CONTRACT_VERSION
    generation_enabled: bool = True


@dataclass(frozen=True)
class Request:
    discipline_id: str
    context: Mapping[str, Any]
    owner: Owner | None = None  # Offline/pure planning can omit persistence scope.
    contract_version: int = CONTRACT_VERSION


@dataclass(frozen=True)
class Outcome:
    status: str
    payload: Mapping[str, Any]
    contract_version: int = CONTRACT_VERSION

    def __post_init__(self):
        if self.status not in ('proposal', 'hold', 'needs_information', 'unsupported', 'deferred'):
            raise CoachingError('invalid_result', 'Unknown coaching outcome.')


@dataclass(frozen=True)
class ProviderTask:
    name: str
    instructions: str
    payload: Mapping[str, Any]
    schema: Mapping[str, Any]
    max_output_tokens: int


class Provider(Protocol):
    def complete(self, task: ProviderTask) -> Mapping[str, Any]: ...


class ReviewReadinessCapability(Protocol):
    """Optional deterministic review preflight, before any no-evidence shortcut."""
    def review_readiness(self, request: Request, feedback: str) -> Mapping[str, Any] | None: ...


class AdaptiveReviewCapability(Protocol):
    def review_lifecycle(self,request:Request,current:Mapping[str,Any])->Mapping[str,Any]: ...


class GenerationCapability(Protocol):
    manifest: Manifest
    def generate(self, request: Request, provider: Any) -> Outcome: ...
    def read_history(self, payload: Mapping[str, Any]) -> Mapping[str, Any]: ...


class ProgrammeReader(Protocol):
    def read(self, owner: Owner, plan_id: int) -> Mapping[str, Any]: ...


class Goal(TypedDict):
    schema_version: int
    objective: str
    priority: str
    target_date: str | None
    parameters: dict[str, Any]


class Phase(TypedDict):
    id: str
    purpose: str
    entry_criteria: list[str]
    exit_criteria: list[str]
    milestones: list[str]
    horizon_weeks: int
    horizon_reason: str


class Roadmap(TypedDict):
    feasibility: str
    assessment: str
    questions: list[str]
    assumptions: list[str]
    phases: list[Phase]


class ProposalRepository(Protocol):
    def claim(self, owner: Owner, key: str, digest: str, module_id: str, context: Mapping[str, Any]) -> Mapping[str, Any]: ...
    def save_roadmap(self, owner: Owner, request_id: int, goal: Goal, roadmap: Roadmap, context: Mapping[str, Any]) -> int: ...
    def finish(self, owner: Owner, request_id: int, result: Mapping[str, Any]) -> Mapping[str, Any]: ...
    def fail(self, owner: Owner, request_id: int, code: str) -> None: ...
    def current(self, owner: Owner) -> Mapping[str, Any] | None: ...
    def record_review(self, owner: Owner, roadmap_id: int, decision: Mapping[str, Any], context: Mapping[str, Any], expected_revision: int) -> Mapping[str, Any]: ...
