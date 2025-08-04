from django.db import models

class APECSurveyResponse(models.Model):
    # Раздел 1
    company_name = models.CharField(max_length=200, blank=True, null=True)
    activity_sector = models.JSONField()  # список, обязателен
    activity_sector_other = models.CharField(max_length=200, blank=True, null=True)
    sales_markets = models.TextField(blank=True, null=True)
    turnover_percentage = models.CharField(max_length=50, blank=True, null=True)

    # Раздел 2
    competition_level = models.CharField(max_length=50, blank=True, null=True)
    market_barriers = models.JSONField()
    market_barriers_other = models.CharField(max_length=200, blank=True, null=True)
    promising_countries = models.TextField(blank=True, null=True)

    # Раздел 3
    certification_difficulty = models.CharField(max_length=100, blank=True, null=True)
    regulatory_bodies = models.TextField(blank=True, null=True)
    regulation_changes = models.TextField(blank=True, null=True)

    # Раздел 4
    funding_sources = models.JSONField()
    funding_sources_other = models.CharField(max_length=200, blank=True, null=True)
    joint_projects = models.CharField(max_length=100, blank=True, null=True)
    joint_project_details = models.CharField(max_length=300, blank=True, null=True)

    # Раздел 5
    innovation_directions = models.JSONField()
    innovation_directions_other = models.CharField(max_length=200, blank=True, null=True)
    platform_support = models.CharField(max_length=200, blank=True, null=True)
    platform_reservations = models.CharField(max_length=300, blank=True, null=True)
    platform_functions = models.JSONField()
    platform_functions_other = models.CharField(max_length=200, blank=True, null=True)
    support_measures = models.JSONField()
    support_measures_other = models.CharField(max_length=200, blank=True, null=True)

    # Заключение
    suggestions = models.TextField(blank=True, null=True)

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name or 'No Name'} ({self.submitted_at.strftime('%Y-%m-%d')})"
