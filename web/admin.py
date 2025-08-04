from django.contrib import admin
from django.urls import path
from django.template.response import TemplateResponse
from collections import Counter
from .models import APECSurveyResponse

class APECSurveyAdmin(admin.ModelAdmin):
    change_list_template = "admin/apec_change_list.html"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("analytics/", self.admin_site.admin_view(self.analytics_view), name="apec-analytics"),
        ]
        return custom_urls + urls

    def analytics_view(self, request):
        qs = APECSurveyResponse.objects.all()

        def count_field(field_name):
            return dict(Counter(qs.values_list(field_name, flat=True)))

        def count_json_field(field_name):
            counter = Counter()
            for obj in qs:
                values = getattr(obj, field_name) or []
                counter.update(values)
            return dict(counter)

        def count_text_field(field_name, limit=50):
            counter = Counter()
            for obj in qs:
                value = getattr(obj, field_name)
                if value:
                    value = value.strip()
                    counter[value] += 1
            return counter.most_common(limit)

        chart_definitions = [
            ("Распределение % оборота", "turnover_percentage", "turnoverChart", "choice"),
            ("Уровень конкуренции", "competition_level", "competitionChart", "choice"),
            ("Сложность сертификации", "certification_difficulty", "certificationChart", "choice"),
            ("Совместные проекты", "joint_projects", "jointProjectsChart", "choice"),
            ("Отношение к платформе", "platform_support", "platformSupportChart", "choice"),
            ("Сферы деятельности", "activity_sector", "activitySectorChart", "json"),
            ("Основные барьеры", "market_barriers", "marketBarriersChart", "json"),
            ("Источники финансирования", "funding_sources", "fundingSourcesChart", "json"),
            ("Направления инноваций", "innovation_directions", "innovationDirectionsChart", "json"),
            ("Функции платформы", "platform_functions", "platformFunctionsChart", "json"),
            ("Меры поддержки", "support_measures", "supportMeasuresChart", "json"),
        ]

        charts = []
        for title, field, canvas_id, field_type in chart_definitions:
            if field_type == "json":
                data = count_json_field(field)
            else:
                data = count_field(field)
            charts.append({
                "title": title,
                "canvas_id": canvas_id,
                "labels": list(data.keys()),
                "values": list(data.values()),
            })

        text_fields = [
            ("Основные рынки сбыта", "sales_markets"),
            ("Перспективные страны", "promising_countries"),
            ("Взаимодействие с регуляторами", "regulatory_bodies"),
            ("Желаемые изменения", "regulation_changes"),
            ("Формы сотрудничества", "joint_project_details"),
            ("Замечания по платформе", "platform_reservations"),
            ("Предложения по улучшению", "suggestions"),
        ]

        text_data = []
        for title, field in text_fields:
            counts = count_text_field(field)
            text_data.append({
                "title": title,
                "field": field,
                "counts": counts,
            })

        context = {
            "title": "Аналитика по опросу APEC",
            "charts": charts,
            "text_data": text_data,
            **self.admin_site.each_context(request),
        }

        return TemplateResponse(request, "admin/apec_analytics.html", context)

admin.site.register(APECSurveyResponse, APECSurveyAdmin)