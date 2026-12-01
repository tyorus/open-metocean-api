"""Provider protocol contract tests using a synthetic test double."""

from datetime import UTC, datetime, timedelta

from open_metocean_api.domain.models.metocean import (
    Coordinates,
    DataPoint,
    Provenance,
    TimeSeries,
    VariableQuantity,
)
from open_metocean_api.domain.providers.base import MetoceanProvider, ProviderMetadata


class SyntheticProvider:
    """Deterministic test double. Not mounted on the public API."""

    @property
    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            provider_id="synthetic_test",
            name="Synthetic Test Provider",
            capabilities=["series"],
            description="Test-only synthetic provider",
        )

    def get_series(
        self,
        location: Coordinates,
        *,
        start: datetime,
        end: datetime,
        variable_code: str,
    ) -> TimeSeries:
        return TimeSeries(
            location=location,
            variable=VariableQuantity(code=variable_code, unit="m"),
            product_kind="synthetic",
            vertical_reference=None,
            points=[
                DataPoint(time=start, value=0.0),
                DataPoint(time=end, value=None),
            ],
            provenance=Provenance(
                provider_id=self.metadata.provider_id,
                is_synthetic=True,
                attribution="Synthetic test fixture",
            ),
            warnings=["Synthetic data for tests only."],
        )


def test_synthetic_provider_satisfies_protocol() -> None:
    provider: MetoceanProvider = SyntheticProvider()
    assert isinstance(provider, MetoceanProvider)
    assert provider.metadata.provider_id == "synthetic_test"


def test_synthetic_provider_returns_traceable_series() -> None:
    provider = SyntheticProvider()
    start = datetime(2026, 5, 1, tzinfo=UTC)
    end = start + timedelta(hours=1)
    series = provider.get_series(
        Coordinates(latitude=-6.2, longitude=106.8),
        start=start,
        end=end,
        variable_code="sea_level",
    )
    assert series.provenance.is_synthetic is True
    assert series.points[1].value is None
    assert "Synthetic" in series.warnings[0]
