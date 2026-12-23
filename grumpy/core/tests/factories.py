import factory
from factory.django import DjangoModelFactory
from factory.faker import Faker as FactoryFaker

from grumpy.core.models import GrumpySettings

class GrumpySettingsFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = GrumpySettings

    allow_signin = FactoryFaker("boolean")
    allow_signup = FactoryFaker("boolean")
    require_approval = FactoryFaker("boolean")

    # just accept the default values of other fields
