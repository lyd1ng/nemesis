"""
Implements query command

Date:   20261018
Author: Lyding Anrie Brumm.
"""

from dateutil import parser as date_parser
from nemesis.repository import Repository


def query_experiments(
    filters: list[tuple[str, str, str]], repository: Repository
) -> list[int]:
    """
    Query the database for experiment ids subject to various filters
    """
    for i, filter in enumerate(filters):
        if filter[0] in ["start_time", "end_time"]:
            epoch_time = date_parser.parse(filter[2]).timestamp()
            filters[i] = (filter[0], filter[1], str(epoch_time))
    return repository.get_experiment_ids(filters)
