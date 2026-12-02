from buf.validate import validate_pb2 as _validate_pb2
from cobotar_protocol.common.v1 import external_references_pb2 as _external_references_pb2
from cobotar_protocol.process.v1 import sequence_definition_pb2 as _sequence_definition_pb2
from cobotar_protocol.process.v1 import task_definition_pb2 as _task_definition_pb2
from cobotar_protocol.validation.v1 import predefined_string_rules_pb2 as _predefined_string_rules_pb2
from cobotar_protocol.variance.v1 import variant_condition_pb2 as _variant_condition_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProcessType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROCESS_TYPE_UNSPECIFIED: _ClassVar[ProcessType]
    PROCESS_TYPE_ASSEMBLY: _ClassVar[ProcessType]
    PROCESS_TYPE_DISASSEMBLY: _ClassVar[ProcessType]
    PROCESS_TYPE_INSPECTION: _ClassVar[ProcessType]
    PROCESS_TYPE_CHECKLIST: _ClassVar[ProcessType]
    PROCESS_TYPE_KITTING: _ClassVar[ProcessType]
    PROCESS_TYPE_MAINTENANCE: _ClassVar[ProcessType]
PROCESS_TYPE_UNSPECIFIED: ProcessType
PROCESS_TYPE_ASSEMBLY: ProcessType
PROCESS_TYPE_DISASSEMBLY: ProcessType
PROCESS_TYPE_INSPECTION: ProcessType
PROCESS_TYPE_CHECKLIST: ProcessType
PROCESS_TYPE_KITTING: ProcessType
PROCESS_TYPE_MAINTENANCE: ProcessType

class RecipeApplicability(_message.Message):
    __slots__ = ("include", "exclude")
    INCLUDE_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_FIELD_NUMBER: _ClassVar[int]
    include: _variant_condition_pb2.VariantCondition
    exclude: _containers.RepeatedCompositeFieldContainer[_variant_condition_pb2.VariantCondition]
    def __init__(self, include: _Optional[_Union[_variant_condition_pb2.VariantCondition, _Mapping]] = ..., exclude: _Optional[_Iterable[_Union[_variant_condition_pb2.VariantCondition, _Mapping]]] = ...) -> None: ...

class ProcessRecipe(_message.Message):
    __slots__ = ("id", "name", "icon", "description", "type", "product_definition_id", "applicability", "root_sequence_id", "sequence_ids", "task_ids", "supported_container_definition_ids", "external_references", "revision")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_DEFINITION_ID_FIELD_NUMBER: _ClassVar[int]
    APPLICABILITY_FIELD_NUMBER: _ClassVar[int]
    ROOT_SEQUENCE_ID_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_IDS_FIELD_NUMBER: _ClassVar[int]
    TASK_IDS_FIELD_NUMBER: _ClassVar[int]
    SUPPORTED_CONTAINER_DEFINITION_IDS_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_REFERENCES_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    icon: str
    description: str
    type: ProcessType
    product_definition_id: str
    applicability: RecipeApplicability
    root_sequence_id: str
    sequence_ids: _containers.RepeatedScalarFieldContainer[str]
    task_ids: _containers.RepeatedScalarFieldContainer[str]
    supported_container_definition_ids: _containers.RepeatedScalarFieldContainer[str]
    external_references: _containers.RepeatedCompositeFieldContainer[_external_references_pb2.ExternalReference]
    revision: int
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., icon: _Optional[str] = ..., description: _Optional[str] = ..., type: _Optional[_Union[ProcessType, str]] = ..., product_definition_id: _Optional[str] = ..., applicability: _Optional[_Union[RecipeApplicability, _Mapping]] = ..., root_sequence_id: _Optional[str] = ..., sequence_ids: _Optional[_Iterable[str]] = ..., task_ids: _Optional[_Iterable[str]] = ..., supported_container_definition_ids: _Optional[_Iterable[str]] = ..., external_references: _Optional[_Iterable[_Union[_external_references_pb2.ExternalReference, _Mapping]]] = ..., revision: _Optional[int] = ...) -> None: ...

class ProcessRecipes(_message.Message):
    __slots__ = ("items",)
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[ProcessRecipe]
    def __init__(self, items: _Optional[_Iterable[_Union[ProcessRecipe, _Mapping]]] = ...) -> None: ...

class CreateProcessRecipe(_message.Message):
    __slots__ = ("recipe", "sequences", "tasks")
    RECIPE_FIELD_NUMBER: _ClassVar[int]
    SEQUENCES_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    recipe: ProcessRecipe
    sequences: _containers.RepeatedCompositeFieldContainer[_sequence_definition_pb2.SequenceDefinition]
    tasks: _containers.RepeatedCompositeFieldContainer[_task_definition_pb2.TaskDefinition]
    def __init__(self, recipe: _Optional[_Union[ProcessRecipe, _Mapping]] = ..., sequences: _Optional[_Iterable[_Union[_sequence_definition_pb2.SequenceDefinition, _Mapping]]] = ..., tasks: _Optional[_Iterable[_Union[_task_definition_pb2.TaskDefinition, _Mapping]]] = ...) -> None: ...

class UpdateSequenceDefinition(_message.Message):
    __slots__ = ("sequence", "recipe_revision")
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    sequence: _sequence_definition_pb2.SequenceDefinition
    recipe_revision: int
    def __init__(self, sequence: _Optional[_Union[_sequence_definition_pb2.SequenceDefinition, _Mapping]] = ..., recipe_revision: _Optional[int] = ...) -> None: ...

class UpdateTaskDefinition(_message.Message):
    __slots__ = ("task", "recipe_revision")
    TASK_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    task: _task_definition_pb2.TaskDefinition
    recipe_revision: int
    def __init__(self, task: _Optional[_Union[_task_definition_pb2.TaskDefinition, _Mapping]] = ..., recipe_revision: _Optional[int] = ...) -> None: ...

class AddRootSequenceRequest(_message.Message):
    __slots__ = ("recipe_id", "recipe_revision")
    RECIPE_ID_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    recipe_id: str
    recipe_revision: int
    def __init__(self, recipe_id: _Optional[str] = ..., recipe_revision: _Optional[int] = ...) -> None: ...

class AddChildSequenceRequest(_message.Message):
    __slots__ = ("recipe_id", "sequence_id", "recipe_revision")
    RECIPE_ID_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_ID_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    recipe_id: str
    sequence_id: str
    recipe_revision: int
    def __init__(self, recipe_id: _Optional[str] = ..., sequence_id: _Optional[str] = ..., recipe_revision: _Optional[int] = ...) -> None: ...

class RemoveSequenceRequest(_message.Message):
    __slots__ = ("recipe_id", "sequence_id", "try_keep_children", "recipe_revision")
    RECIPE_ID_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_ID_FIELD_NUMBER: _ClassVar[int]
    TRY_KEEP_CHILDREN_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    recipe_id: str
    sequence_id: str
    try_keep_children: bool
    recipe_revision: int
    def __init__(self, recipe_id: _Optional[str] = ..., sequence_id: _Optional[str] = ..., try_keep_children: bool = ..., recipe_revision: _Optional[int] = ...) -> None: ...

class AddChildTaskRequest(_message.Message):
    __slots__ = ("recipe_id", "sequence_id", "recipe_revision")
    RECIPE_ID_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_ID_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    recipe_id: str
    sequence_id: str
    recipe_revision: int
    def __init__(self, recipe_id: _Optional[str] = ..., sequence_id: _Optional[str] = ..., recipe_revision: _Optional[int] = ...) -> None: ...

class MoveTaskRequest(_message.Message):
    __slots__ = ("recipe_id", "task_id", "destination_sequence_id", "recipe_revision", "task")
    RECIPE_ID_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_SEQUENCE_ID_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    TASK_FIELD_NUMBER: _ClassVar[int]
    recipe_id: str
    task_id: str
    destination_sequence_id: str
    recipe_revision: int
    task: _task_definition_pb2.TaskDefinition
    def __init__(self, recipe_id: _Optional[str] = ..., task_id: _Optional[str] = ..., destination_sequence_id: _Optional[str] = ..., recipe_revision: _Optional[int] = ..., task: _Optional[_Union[_task_definition_pb2.TaskDefinition, _Mapping]] = ...) -> None: ...

class RemoveTaskRequest(_message.Message):
    __slots__ = ("recipe_id", "task_id", "recipe_revision")
    RECIPE_ID_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    RECIPE_REVISION_FIELD_NUMBER: _ClassVar[int]
    recipe_id: str
    task_id: str
    recipe_revision: int
    def __init__(self, recipe_id: _Optional[str] = ..., task_id: _Optional[str] = ..., recipe_revision: _Optional[int] = ...) -> None: ...
