"""
A module exposing data-file encoders and decoders.
"""

# internal
from vcorelib.io.abc import FileEntity, Serializable
from vcorelib.io.arbiter import ARBITER, DataArbiter, encode_if_different
from vcorelib.io.fifo import BinaryMessage, ByteFifo
from vcorelib.io.file_writer import IndentedFileWriter
from vcorelib.io.types import (
    DataDecoder,
    DataEncoder,
    DataStream,
    EncodeResult,
    FileExtension,
    JsonArray,
    JsonObject,
    JsonPrimitive,
    JsonValue,
    LoadResult,
    StreamProcessor,
)

DEFAULT_INCLUDES_KEY = "includes"

__all__ = [
    "ARBITER",
    "DEFAULT_INCLUDES_KEY",
    "BinaryMessage",
    "ByteFifo",
    "DataArbiter",
    "DataDecoder",
    "DataEncoder",
    "DataStream",
    "EncodeResult",
    "FileEntity",
    "FileExtension",
    "IndentedFileWriter",
    "JsonArray",
    "JsonObject",
    "JsonPrimitive",
    "JsonValue",
    "LoadResult",
    "Serializable",
    "StreamProcessor",
    "encode_if_different",
]
