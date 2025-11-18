"""
Page Object Models for EnergyInsite
"""
from .base_page import BasePage
from .login_page import LoginPage
from .dashboard_page import DashboardPage
from .forecast_page import ForecastPage
from .location_page import LocationPage

__all__ = [
    'BasePage',
    'LoginPage',
    'DashboardPage',
    'ForecastPage',
    'LocationPage'
]
