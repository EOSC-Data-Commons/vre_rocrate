from __future__ import annotations

from datetime import datetime, timezone
from pathlib import PurePosixPath
from typing import Any

from ..constants import (
    VRE_TYPE_TO_PROGRAMMING_LANGUAGE,
    VRE_TYPE_TO_DISPLAY_NAME,
    VRE_TYPE_TO_LANGUAGE_URL,
    resolve_vre_type,
    VRE_TYPE_TO_DEFAULT_RUNTIME_PLATFORM,
)
from ..models.infrastructure import RuntimePlatform
from ..models.launch import (
    VRELaunchRequest,
    ToolMeta,
    LaunchInput,
    SlotDefinition,
    FileInput,
    DatasetHandle,
)

# ------------------------------------------------------------------
# Module-level helpers
# ------------------------------------------------------------------

_EXTENSION_TO_MIME: dict[str, str] = {
    ".ipynb": "application/x-ipynb+json",
    ".py": "text/x-python",
    ".csv": "text/csv",
    ".json": "application/json",
    ".fastq": "application/fastq",
    ".txt": "text/plain",
    ".sh": "text/x-shellscript",
    ".ga": "application/galaxy",
    ".tiff": "image/tiff",
    ".tif": "image/tiff",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
}


def _infer_encoding_format(url: str) -> str | None:
    """Infer MIME type from a URL's file extension."""
    suffix = PurePosixPath(url).suffix.lower()
    return _EXTENSION_TO_MIME.get(suffix)


def _extract_filename_from_url(url: str) -> str:
    """Extract the final path segment (filename) from a URL."""
    return PurePosixPath(url).name


def _file_id(f: FileInput) -> str:
    return f.url or f.name


# Entity id of the Infrastructure Manager (TOSCA deployment) RuntimePlatform
# — the id the tosca fixtures established for it.
_DESTINATION_ID = "#destination"


# Placeholder license entity — the builder cannot assert a concrete license
# on behalf of crate producers; consumers see an honest "Unspecified" node.
_LICENSE_PLACEHOLDER_ID = "#license-unspecified"


class RocrateBuilder:
    """Builds a complete ROCrate JSON dict from a VRELaunchRequest."""

    def __init__(
        self,
        request: VRELaunchRequest,
    ):
        self.request = request
        self.tool: ToolMeta = request.tool
        self.vre_type = resolve_vre_type(self.tool)
        self.programming_language = VRE_TYPE_TO_PROGRAMMING_LANGUAGE.get(
            self.vre_type, ""
        )
        self.display_name = VRE_TYPE_TO_DISPLAY_NAME.get(self.vre_type, "")
        self.language_url = VRE_TYPE_TO_LANGUAGE_URL.get(self.vre_type, "")
        self.lang_id = f"#{self.vre_type}-lang"
        self.now_iso = datetime.now(timezone.utc).isoformat()
        self.graph: list[dict[str, Any]] = []

    def _runtime_platform(self) -> str | dict[str, str]:
        if isinstance(self.request.runtime_platform, RuntimePlatform):
            return {"@id": _DESTINATION_ID}
        if self.request.runtime_platform:
            return self.request.runtime_platform
        return VRE_TYPE_TO_DEFAULT_RUNTIME_PLATFORM.get(self.vre_type, "")

    def _add_metadata_descriptor(self) -> None:
        self.graph.append(
            {
                "@id": "ro-crate-metadata.json",
                "@type": "CreativeWork",
                "about": {"@id": "./"},
                "conformsTo": {"@id": "https://w3id.org/ro/crate/1.1"},
            }
        )

    def _slot_files(self) -> list[FileInput]:
        return [
            sv for sv in self.request.input.slots.values() if isinstance(sv, FileInput)
        ]

    def _input_files(self) -> list[FileInput]:
        return list(self.request.input.files.values())

    def _all_files(self) -> list[FileInput]:
        return self._slot_files() + self._input_files()

    def _slot_datasets(self) -> list[DatasetHandle]:
        return [sv for sv in self.request.input.slots.values()
                if isinstance(sv, DatasetHandle)]

    def _all_datasets(self) -> list[DatasetHandle]:
        datasets = self._slot_datasets()
        if self.request.input.dataset is not None:
            datasets.append(self.request.input.dataset)
        return datasets

    def _add_root_dataset(self) -> None:
        name = f"Root dataset for tool: {self.tool.name}"
        description = "N/A"

        has_part: list[dict[str, str]] = [{"@id": self.tool.uri}]
        for fid in dict.fromkeys(_file_id(f) for f in self._all_files()):
            has_part.append({"@id": fid})

        for durl in dict.fromkeys(d.url for d in self._all_datasets()):
            has_part.append({"@id": durl})

        self.graph.append(
            {
                "@id": "./",
                "@type": "Dataset",
                "name": name,
                "description": description,
                "datePublished": self.now_iso,
                "license": {"@id": _LICENSE_PLACEHOLDER_ID},
                "creator": {"@id": "#author-dispatcher"},
                "mainEntity": {"@id": self.tool.uri},
                "hasPart": has_part,
            }
        )

    def _add_workflow_entity(self) -> None:
        encoding_format = _infer_encoding_format(self.tool.uri)
        now_date = datetime.now(timezone.utc).date().isoformat()

        workflow_types = ["SoftwareSourceCode", "ComputationalWorkflow"]
        if encoding_format:
            workflow_types.insert(0, "File")

        workflow_entity: dict[str, Any] = {
            "@id": self.tool.uri,
            "@type": workflow_types,
            "conformsTo": {
                "@id": "https://bioschemas.org/profiles/ComputationalWorkflow/0.5-DRAFT-2020_07_21/"
            },
            "name": self.tool.name or _extract_filename_from_url(self.tool.uri),
            "description": self.tool.description or "N/A",
            "programmingLanguage": {"@id": self.lang_id},
            "creator": {"@id": "#author-dispatcher"},
            "dateCreated": now_date,
            "license": {"@id": _LICENSE_PLACEHOLDER_ID},
            "sdPublisher": {"@id": "#workflow-hub"},
            "version": self.tool.version,
            "runtimePlatform": self._runtime_platform(),
        }
        if encoding_format:
            workflow_entity["encodingFormat"] = encoding_format
        if self.tool.docker_image:
            workflow_entity["dockerImage"] = self.tool.docker_image

        input_refs: list[dict[str, str]] = []
        for slot in self.tool.slots:
            input_refs.append({"@id": f"#input-{slot.id}"})
        if input_refs:
            workflow_entity["input"] = input_refs

        self.graph.append(workflow_entity)

    def _add_programming_language(self) -> None:
        self.graph.append(
            {
                "@id": self.lang_id,
                "@type": "ComputerLanguage",
                "identifier": self.programming_language,
                "name": self.display_name,
                "url": self.language_url,
            }
        )

    def _add_runtime_platform_entity(self) -> None:
        """Emit the #destination RuntimePlatform entity (Infrastructure
        Manager) and its staged input files.

        Staged files hang off the infrastructure, not the crate payload:
        each is referenced only from #destination.input[], never from the
        root hasPart — data reaches the deployed VM through provisioning
        (contentLocation), not the workflow engine's upload.
        """
        rp = self.request.runtime_platform
        if not isinstance(rp, RuntimePlatform):
            return

        entity: dict[str, Any] = {
            "@id": _DESTINATION_ID,
            "@type": "RuntimePlatform",
            "name": rp.name,
        }
        if rp.memory:
            entity["memoryRequirements"] = rp.memory
        processors = [f"{rp.num_cpus} vCPU"]
        if rp.num_gpus:
            processors.append(f"{rp.num_gpus} GPU")
        entity["processorRequirements"] = processors
        if rp.storage:
            entity["storageRequirements"] = rp.storage
        if rp.install_url:
            entity["installUrl"] = rp.install_url
        if rp.input_files:
            entity["input"] = [{"@id": im.url} for im in rp.input_files]
        self.graph.append(entity)

        for im in rp.input_files:
            staged: dict[str, Any] = {"@id": im.url, "@type": "File"}
            if im.destination is not None:
                staged["contentLocation"] = (
                    f"{im.compute_node}:{im.destination}"
                    if im.compute_node
                    else im.destination
                )
            self.graph.append(staged)

    def _build_file_entity(self, f: FileInput) -> dict[str, Any]:
        file_entity: dict[str, Any] = {
            "@id": _file_id(f),
            "@type": "File",
            "name": f.name,
            "license": {"@id": _LICENSE_PLACEHOLDER_ID},
        }
        if f.mime_type:
            file_entity["encodingFormat"] = f.mime_type
        if f.url:
            file_entity["url"] = f.url
        if f.size_bytes is not None:
            file_entity["contentSize"] = f.size_bytes
        if f.checksum and f.checksum_type == "sha256":
            file_entity["sha256"] = f.checksum
        if f.onedata_domain:
            file_entity["onedata:onezoneDomain"] = f.onedata_domain
        if f.onedata_file_id:
            file_entity["onedata:fileId"] = f.onedata_file_id
        return file_entity

    def _add_file_entities(self) -> None:
        """Emit one File entity per distinct file id (Dispatcher #166).

        Several slots (or a slot and a free-form file) may bind the same
        download URL — one file on disk is one File entity, referenced
        by every binding. The first occurrence builds and names the
        entity; later ones only fill in attributes left unset.
        """
        entities: dict[str, dict[str, Any]] = {}
        for f in self._all_files():
            entity = self._build_file_entity(f)
            target = entities.setdefault(entity["@id"], entity)
            for key, value in entity.items():
                target.setdefault(key, value)
        self.graph.extend(entities.values())

    def _add_formal_parameters(self) -> None:
        for slot in self.tool.slots:
            fp: dict[str, Any] = {
                "@id": f"#input-{slot.id}",
                "@type": "FormalParameter",
                "name": slot.name,
                "additionalType": slot.slot_type,
                "required": not slot.is_optional,
            }
            slot_value = self.request.input.slots.get(slot.name)
            if slot_value is not None:
                if isinstance(slot_value, FileInput):
                    fp["defaultValue"] = {"@id": _file_id(slot_value)}
                elif isinstance(slot_value, DatasetHandle):
                    fp["defaultValue"] = {"@id": slot_value.url}
                else:
                    fp["defaultValue"] = slot_value
            self.graph.append(fp)

    def _add_dataset_entity(self) -> None:
        """Emit one Dataset entity per distinct url.

        A slot fill and the crate-level attachment may reference the same
        collection — one dataset is one Dataset entity, referenced by every
        binding. The first occurrence builds and names the entity; later
        ones only fill in attributes left unset.
        """
        if not self._all_datasets():
            return
        entities: dict[str, dict[str, Any]] = {}
        for d in self._all_datasets():
            entity = {
                "@id": d.url,
                "@type": "Dataset",
                "name": d.title,
                "description": d.description,
            }
            target = entities.setdefault(entity["@id"], entity)
            for key, value in entity.items():
                target.setdefault(key, value)
        self.graph.extend(entities.values())

    def _add_tool_metadata_entity(self) -> None:
        if not self.tool.raw_definition:
            return
        self.graph.append(
            {
                "@id": "#tool-metadata",
                "@type": "Thing",
                "rawDefinition": self.tool.raw_definition,
            }
        )

    def _add_supporting_entities(self) -> None:
        self.graph.append(
            {
                "@id": "#author-dispatcher",
                "@type": "Person",
                "name": "Dispatcher System",
            }
        )
        self.graph.append(
            {
                "@id": "#workflow-hub",
                "@type": "Organization",
                "name": "Example Workflow Hub",
                "url": "http://example.com/workflows/",
            }
        )
        self.graph.append(
            {
                "@id": _LICENSE_PLACEHOLDER_ID,
                "@type": "CreativeWork",
                "name": "Unspecified license",
                "description": "License not specified by the crate producer",
            }
        )

    def _check_unique_entity_ids(self) -> None:
        """Refuse to return a crate whose @graph entity ids are not unique.

        ValidationPipeline rejects duplicate ids at parse time, so the
        builder must never emit one (round-trip invariant). This catches
        producer mistakes the structural code cannot, e.g. a file id
        equal to the workflow or dataset id, or repeated tool.slots ids.
        """
        seen: set[str] = set()
        for entity in self.graph:
            eid = entity["@id"]
            if eid in seen:
                raise ValueError(
                    f"Duplicate entity id '{eid}' in the built crate — "
                    "file ids must not collide with the workflow, dataset "
                    "or slot ids"
                )
            seen.add(eid)

    def build(self) -> dict[str, Any]:
        self._add_metadata_descriptor()
        self._add_root_dataset()
        self._add_workflow_entity()
        self._add_programming_language()
        self._add_runtime_platform_entity()
        self._add_file_entities()
        self._add_formal_parameters()
        self._add_dataset_entity()
        self._add_tool_metadata_entity()
        self._add_supporting_entities()
        self._check_unique_entity_ids()
        return {
            "@context": "https://w3id.org/ro/crate/1.1/context",
            "@graph": self.graph,
        }

    @staticmethod
    def build_from_launch_request(request: VRELaunchRequest) -> dict[str, Any]:
        """Convert a VRELaunchRequest into a complete ROCrate JSON dict."""
        return RocrateBuilder(request).build()
