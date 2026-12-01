from cobotar_protocol.ar.v1 import input_slot_pb2 as _input_slot_pb2
from buf.validate import validate_pb2 as _validate_pb2
from cobotar_protocol.validation.v1 import predefined_string_rules_pb2 as _predefined_string_rules_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DefinitionGeneration(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEFINITION_GENERATION_UNSPECIFIED: _ClassVar[DefinitionGeneration]
    DEFINITION_GENERATION_AUTO: _ClassVar[DefinitionGeneration]
    DEFINITION_GENERATION_AUTO_WITH_TASK_DATA: _ClassVar[DefinitionGeneration]
    DEFINITION_GENERATION_AUTHOR_ONLY: _ClassVar[DefinitionGeneration]
DEFINITION_GENERATION_UNSPECIFIED: DefinitionGeneration
DEFINITION_GENERATION_AUTO: DefinitionGeneration
DEFINITION_GENERATION_AUTO_WITH_TASK_DATA: DefinitionGeneration
DEFINITION_GENERATION_AUTHOR_ONLY: DefinitionGeneration

class ContextInput(_message.Message):
    __slots__ = ("property_key", "context")
    PROPERTY_KEY_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    property_key: str
    context: _input_slot_pb2.ARContextSlotType
    def __init__(self, property_key: _Optional[str] = ..., context: _Optional[_Union[_input_slot_pb2.ARContextSlotType, str]] = ...) -> None: ...
