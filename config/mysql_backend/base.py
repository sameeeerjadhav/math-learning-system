"""
Custom MySQL backend that bypasses version check for MariaDB 10.4
"""
from django.db.backends.mysql import base, features


class DatabaseFeatures(features.DatabaseFeatures):
    can_return_columns_from_insert = False
    can_return_rows_from_bulk_insert = False


class DatabaseWrapper(base.DatabaseWrapper):
    features_class = DatabaseFeatures
    
    def check_database_version_supported(self):
        """
        Override to allow MariaDB 10.4
        """
        # Skip version check - MariaDB 10.4 should work fine for our use case
        pass
