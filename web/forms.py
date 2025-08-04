from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from .models import APECSurveyResponse

from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from .models import APECSurveyResponse


class APECSurveyForm(forms.ModelForm):
    # Section 1 choices
    ACTIVITY_SECTOR_CHOICES = [
        ('Медицинская техника', 'Medical Equipment'),
        ('Фармакологические препараты', 'Pharmaceuticals'),
        ('Биотехнологии', 'Biotechnology'),
        ('Другое', 'Other'),
    ]
    TURNOVER_CHOICES = [
        ('Менее 10%', 'Less than 10%'),
        ('10-30%', '10-30%'),
        ('30-50%', '30-50%'),
        ('Более 50%', 'More than 50%'),
    ]

    # Section 2 choices
    COMPETITION_LEVEL_CHOICES = [
        ('Очень высокий', 'Very High'),
        ('Средний', 'Medium'),
        ('Низкий', 'Low'),
    ]
    MARKET_BARRIERS_CHOICES = [
        ('Строгие регуляторные требования (сертификация, клинические испытания)', 'Strict regulatory requirements (certification, clinical trials)'),
        ('Высокая конкуренция с локальными производителями', 'High competition with local producers'),
        ('Трудности с защитой интеллектуальной собственности', 'Intellectual property protection issues'),
        ('Культурные и языковые барьеры', 'Cultural and language barriers'),
        ('Логистические и таможенные сложности', 'Logistics and customs difficulties'),
        ('Недостаточный доступ к местным дистрибьюторам', 'Limited access to local distributors'),
        ('Другое', 'Other'),
    ]

    # Section 3 choices
    CERTIFICATION_DIFFICULTY_CHOICES = [
        ('Значительно сложнее, чем в других регионах', 'Much harder than in other regions'),
        ('Сопоставимо с другими рынками', 'Comparable to other markets'),
        ('Проще, чем в ЕС/США', 'Easier than in EU/US'),
    ]

    # Section 4 choices
    FUNDING_SOURCES_CHOICES = [
        ('Собственные средства', 'Own funds'),
        ('Государственная поддержка (гранты, экспортные субсидии)', 'Government support (grants, export subsidies)'),
        ('Местные инвесторы/венчурные фонды АТЭС', 'Local investors/venture funds in APEC'),
        ('Партнерства с региональными фармкомпаниями', 'Partnerships with regional pharmaceutical companies'),
        ('Другое', 'Other'),
    ]
    JOINT_PROJECTS_CHOICES = [
        ('Да', 'Yes'),
        ('Нет, но рассматриваем', 'No, but considering'),
        ('Нет, не планируем', 'No, not planning'),
    ]

    # Section 5 choices
    INNOVATION_DIRECTIONS_CHOICES = [
        ('Цифровая медицина (ИИ, телемедицина)', 'Digital medicine (AI, telemedicine)'),
        ('Биопрепараты и генная терапия', 'Biologics and gene therapy'),
        ('Медтехника для стареющего населения', 'Medical equipment for aging population'),
        ('Дешевые диагностические решения для развивающихся рынков', 'Affordable diagnostic solutions for emerging markets'),
        ('Другое', 'Other'),
    ]
    PLATFORM_SUPPORT_CHOICES = [
        ('Полностью поддерживаю, данная инициатива позволит ознакомится с передовыми разработками всех стран региона', 'Fully support, this initiative will allow to learn about advanced developments from all countries in the region'),
        ('Нейтрально', 'Neutral'),
        ('Считаю неэффективной инициативой, дублирующей Scopus/WoS', 'Consider it an ineffective initiative duplicating Scopus/WoS'),
    ]
    PLATFORM_FUNCTIONS_CHOICES = [
        ('База данных инновационных проектов и технологий', 'Database of innovative projects and technologies'),
        ('Инструменты для поиска партнеров и инвесторов', 'Tools for finding partners and investors'),
        ('Информация о регуляторных требованиях стран АТЭС', 'Information on regulatory requirements of APEC countries'),
        ('Возможность совместных R&D проектов', 'Opportunities for joint R&D projects'),
        ('Другое', 'Other'),
    ]
    SUPPORT_MEASURES_CHOICES = [
        ('Упрощение регистрации лекарств и оборудования', 'Simplified registration of medicines and equipment'),
        ('Субсидии на локализацию производства', 'Subsidies for production localization'),
        ('Программы акселерации для иностранных стартапов', 'Acceleration programs for foreign startups'),
        ('Другое', 'Other'),
    ]
# Field definitions
    activity_sector = forms.MultipleChoiceField(
        choices=ACTIVITY_SECTOR_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    turnover_percentage = forms.ChoiceField(
        choices=TURNOVER_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    competition_level = forms.ChoiceField(
        choices=COMPETITION_LEVEL_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    market_barriers = forms.MultipleChoiceField(
        choices=MARKET_BARRIERS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    certification_difficulty = forms.ChoiceField(
        choices=CERTIFICATION_DIFFICULTY_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    funding_sources = forms.MultipleChoiceField(
        choices=FUNDING_SOURCES_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    joint_projects = forms.ChoiceField(
        choices=JOINT_PROJECTS_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    innovation_directions = forms.MultipleChoiceField(
        choices=INNOVATION_DIRECTIONS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    platform_support = forms.ChoiceField(
        choices=PLATFORM_SUPPORT_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    platform_functions = forms.MultipleChoiceField(
        choices=PLATFORM_FUNCTIONS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    support_measures = forms.MultipleChoiceField(
        choices=SUPPORT_MEASURES_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )


    class Meta:
        model = APECSurveyResponse
        fields = '__all__'
        labels = {
            'company_name': "1. Company Name (optional):",
            'activity_sector': "2. Activity Sector",
            'activity_sector_other': "Specify Other",
            'sales_markets': "3. Main sales markets in APEC",
            'turnover_percentage': "4. What % of your turnover comes from the APEC region?",
            'competition_level': "5. How do you assess the level of competition in your segment in APEC countries?",
            'market_barriers': "6. What are the main barriers to bringing innovative products to APEC markets?",
            'market_barriers_other': "Specify Other",
            'promising_countries': "7. Which APEC countries are most promising for your innovative products?",
            'certification_difficulty': "8. How do you assess the difficulty of product registration and certification in APEC countries?",
            'regulatory_bodies': "9. Which APEC regulatory bodies have you interacted with?",
            'regulation_changes': "10. What changes in APEC regulations would help accelerate innovation?",
            'funding_sources': "11. What funding sources do you use to enter APEC markets?",
            'funding_sources_other': "Specify Other",
            'joint_projects': "12. Do you have experience with joint projects with companies from APEC?",
            'joint_project_details': "Specify forms of cooperation",
            'innovation_directions': "13. Which innovation areas are most in demand in APEC?",
            'innovation_directions_other': "Specify Other",
            'platform_support': "14. What is your attitude towards creating an international platform for publishing articles on bioinnovation developments in the APEC region?",
            'platform_reservations': "Specify reservations",
            'platform_functions': "15. What additional functions should such a platform have?",
            'platform_functions_other': "Specify Other",
            'support_measures': "16. What support measures from APEC countries could help your business?",
            'support_measures_other': "Specify Other",
            'suggestions': "17. Your suggestions for improving conditions for innovation in APEC:",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, label in self.Meta.labels.items():
            if field_name in self.fields:
                self.fields[field_name].label = label


class APECSurveyForm_ru(forms.ModelForm):
    # Section 1 choices
    ACTIVITY_SECTOR_CHOICES = [
        ('Медицинская техника', 'Медицинская техника'),
        ('Фармакологические препараты', 'Фармакологические препараты'),
        ('Биотехнологии', 'Биотехнологии'),
        ('Другое', 'Другое'),
    ]
    TURNOVER_CHOICES = [
        ('Менее 10%', 'Менее 10%'),
        ('10-30%', '10-30%'),
        ('30-50%', '30-50%'),
        ('Более 50%', 'Более 50%'),
    ]

    # Section 2 choices
    COMPETITION_LEVEL_CHOICES = [
        ('Очень высокий', 'Очень высокий'),
        ('Средний', 'Средний'),
        ('Низкий', 'Низкий'),
    ]
    MARKET_BARRIERS_CHOICES = [
        ('Строгие регуляторные требования (сертификация, клинические испытания)', 'Строгие регуляторные требования (сертификация, клинические испытания)'),
        ('Высокая конкуренция с локальными производителями', 'Высокая конкуренция с локальными производителями'),
        ('Трудности с защитой интеллектуальной собственности', 'Трудности с защитой интеллектуальной собственности'),
        ('Культурные и языковые барьеры', 'Культурные и языковые барьеры'),
        ('Логистические и таможенные сложности', 'Логистические и таможенные сложности'),
        ('Недостаточный доступ к местным дистрибьюторам', 'Недостаточный доступ к местным дистрибьюторам'),
        ('Другое', 'Другое'),
    ]

    # Section 3 choices
    CERTIFICATION_DIFFICULTY_CHOICES = [
        ('Значительно сложнее, чем в других регионах', 'Значительно сложнее, чем в других регионах'),
        ('Сопоставимо с другими рынками', 'Сопоставимо с другими рынками'),
        ('Проще, чем в ЕС/США', 'Проще, чем в ЕС/США'),
    ]

    # Section 4 choices
    FUNDING_SOURCES_CHOICES = [
        ('Собственные средства', 'Собственные средства'),
        ('Государственная поддержка (гранты, экспортные субсидии)', 'Государственная поддержка (гранты, экспортные субсидии)'),
        ('Местные инвесторы/венчурные фонды АТЭС', 'Местные инвесторы/венчурные фонды АТЭС'),
        ('Партнерства с региональными фармкомпаниями', 'Партнерства с региональными фармкомпаниями'),
        ('Другое', 'Другое'),
    ]
    JOINT_PROJECTS_CHOICES = [
        ('Да', 'Да'),
        ('Нет, но рассматриваем', 'Нет, но рассматриваем'),
        ('Нет, не планируем', 'Нет, не планируем'),
    ]

    # Section 5 choices
    INNOVATION_DIRECTIONS_CHOICES = [
        ('Цифровая медицина (ИИ, телемедицина)', 'Цифровая медицина (ИИ, телемедицина)'),
        ('Биопрепараты и генная терапия', 'Биопрепараты и генная терапия'),
        ('Медтехника для стареющего населения', 'Медтехника для стареющего населения'),
        ('Дешевые диагностические решения для развивающихся рынков', 'Дешевые диагностические решения для развивающихся рынков'),
        ('Другое', 'Другое'),
    ]
    PLATFORM_SUPPORT_CHOICES = [
        ('Полностью поддерживаю, данная инициатива позволит ознакомится с передовыми разработками всех стран региона', 'Полностью поддерживаю, данная инициатива позволит ознакомится с передовыми разработками всех стран региона'),
        ('Нейтрально', 'Нейтрально'),
        ('Считаю неэффективной инициативой, дублирующей Scopus/WoS', 'Считаю неэффективной инициативой, дублирующей Scopus/WoS'),
    ]
    PLATFORM_FUNCTIONS_CHOICES = [
        ('База данных инновационных проектов и технологий', 'База данных инновационных проектов и технологий'),
        ('Инструменты для поиска партнеров и инвесторов', 'Инструменты для поиска партнеров и инвесторов'),
        ('Информация о регуляторных требованиях стран АТЭС', 'Информация о регуляторных требованиях стран АТЭС'),
        ('Возможность совместных R&D проектов', 'Возможность совместных R&D проектов'),
        ('Другое', 'Другое'),
    ]
    SUPPORT_MEASURES_CHOICES = [
        ('Упрощение регистрации лекарств и оборудования', 'Упрощение регистрации лекарств и оборудования'),
        ('Субсидии на локализацию производства', 'Субсидии на локализацию производства'),
        ('Программы акселерации для иностранных стартапов', 'Программы акселерации для иностранных стартапов'),
        ('Другое', 'Другое'),
    ]

    # Field definitions    
    activity_sector = forms.MultipleChoiceField(
        choices=ACTIVITY_SECTOR_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    turnover_percentage = forms.ChoiceField(
        choices=TURNOVER_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    competition_level = forms.ChoiceField(
        choices=COMPETITION_LEVEL_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    market_barriers = forms.MultipleChoiceField(
        choices=MARKET_BARRIERS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    certification_difficulty = forms.ChoiceField(
        choices=CERTIFICATION_DIFFICULTY_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    funding_sources = forms.MultipleChoiceField(
        choices=FUNDING_SOURCES_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    joint_projects = forms.ChoiceField(
        choices=JOINT_PROJECTS_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    innovation_directions = forms.MultipleChoiceField(
        choices=INNOVATION_DIRECTIONS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    platform_support = forms.ChoiceField(
        choices=PLATFORM_SUPPORT_CHOICES,
        widget=forms.RadioSelect,
        required=False
    )
    platform_functions = forms.MultipleChoiceField(
        choices=PLATFORM_FUNCTIONS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    support_measures = forms.MultipleChoiceField(
        choices=SUPPORT_MEASURES_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = APECSurveyResponse
        fields = '__all__'
        labels = {
            'company_name': "1. Название компании (по желанию):",
            'activity_sector': "2. Сфера деятельности",
            'activity_sector_other': "Уточните другое",
            'sales_markets': "3. Основные рынки сбыта в АТЭС",
            'turnover_percentage': "4. Какой % вашего оборота приходится на регион АТЭС?",
            'competition_level': "5. Как вы оцениваете уровень конкуренции в вашем сегменте в странах АТЭС?",
            'market_barriers': "6. Какие основные барьеры для вывода инновационных продуктов на рынки АТЭС вы видите?",
            'market_barriers_other': "Уточните другое",
            'promising_countries': "7. Какие страны АТЭС наиболее перспективны для ваших инновационных продуктов?",
            'certification_difficulty': "8. Как вы оцениваете сложность регистрации и сертификации продукции в странах АТЭС?",
            'regulatory_bodies': "9. С какими регуляторными органами АТЭС вы взаимодействовали?",
            'regulation_changes': "10. Какие изменения в регуляторике АТЭС помогли бы ускорить выход инноваций?",
            'funding_sources': "11. Какие источники финансирования вы используете для выхода на рынки АТЭС?",
            'funding_sources_other': "Уточните другое",
            'joint_projects': "12. Есть ли у вас опыт совместных проектов с компаниями из АТЭС?",
            'joint_project_details': "Укажите формы сотрудничества",
            'innovation_directions': "13. Какие направления инноваций наиболее востребованы в АТЭС?",
            'innovation_directions_other': "Уточните другое",
            'platform_support': "14. Как вы относитесь к созданию международной платформы для публикации статей о биоинновационных разработках в регионе АТЭС?",
            'platform_reservations': "Уточните оговорки",
            'platform_functions': "15. Какие дополнительные функции должны быть у такой платформы?",
            'platform_functions_other': "Уточните другое",
            'support_measures': "16. Какие меры поддержки от стран АТЭС могли бы помочь вашему бизнесу?",
            'support_measures_other': "Уточните другое",
            'suggestions': "17. Ваши предложения по улучшению условий для инноваций в АТЭС:",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, label in self.Meta.labels.items():
            if field_name in self.fields:
                self.fields[field_name].label = label