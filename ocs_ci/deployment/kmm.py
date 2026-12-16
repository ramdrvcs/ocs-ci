"""
KMM (Kernel Module Management) operator deployment entry points.

Installation logic lives in :class:`~ocs_ci.utility.operators.KMMOperator`.
"""

import logging

from ocs_ci.framework import config
from ocs_ci.utility.operators import KMMOperator

logger = logging.getLogger(__name__)


def deploy_kmm_operator():
    """
    Deploy KMM operator when ``DEPLOYMENT.kmm_deployment`` is enabled.
    """
    if config.DEPLOYMENT.get("kmm_deployment"):
        logger.info("KMM deployment is enabled in configuration")
        kmm_operator = KMMOperator()
        kmm_operator.deploy_kmm_operator(
            check_kmm_deployed=True,
            check_kmm_ready=True,
        )
    else:
        logger.info("KMM deployment is not enabled in configuration")


def uninstall_kmm_operator(check_kmm_installed=True):
    """
    Uninstall KMM operator when present.

    Args:
        check_kmm_installed (bool): Skip cleanup when Subscription is absent.
    """
    KMMOperator().uninstall_kmm_operator(check_kmm_installed=check_kmm_installed)
