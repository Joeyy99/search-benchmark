"""Dataset data model."""

from dataclasses import dataclass

EXPECTED_DATASET_SIZE = 10


@dataclass(frozen=True)
class Dataset:
    """A dataset plus the search targets used for it.

    Attributes:
        dataset_id: Unique identifier, e.g. ``"random_unsorted_01"``.
        scenario: Short category, e.g. ``"unsorted"``, ``"sorted"``.
        description: Human-readable explanation of the dataset.
        values: The data, in its ORIGINAL order. Must contain exactly
            ``EXPECTED_DATASET_SIZE`` integers.
        successful_targets: Targets that exist in ``values``.
        unsuccessful_targets: Targets that do NOT exist in ``values``.
    """

    dataset_id: str
    scenario: str
    description: str
    values: tuple[int, ...]
    successful_targets: tuple[int, ...]
    unsuccessful_targets: tuple[int, ...]

    @property
    def all_targets(self) -> tuple[int, ...]:
        """Every target, successful ones first. Both algorithms use this list."""
        return self.successful_targets + self.unsuccessful_targets
