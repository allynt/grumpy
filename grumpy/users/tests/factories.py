import factory
from django.db.models.signals import post_save
from factory.django import DjangoModelFactory
from factory.faker import Faker as FactoryFaker

from grumpy.users.models import User, UserProfile


# mute the post_save signal so FactoryBoy controls profile creation
@factory.django.mute_signals(post_save)
class UserFactory(DjangoModelFactory):
    class Meta:
        model = User
        django_get_or_create = ("email",)
        skip_postgeneration_save = True

    profile = factory.RelatedFactory(
        "grumpy.users.tests.factories.UserProfileFactory",
        factory_related_name="user",
    )

    email = factory.Sequence(lambda n: f"user{n}@test.com")
    is_active = True
    is_approved = True

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        password = extracted or FactoryFaker("password").evaluate(
            self, None, {"locale": None}
        )  # generate random pwd if not provided
        self.set_password(password)
        self.raw_password = password  # lets me access pwd during tests
        if create:
            self.save(update_fields=["password"])


class AdminUserFactory(UserFactory):
    # email = factory.Sequence(lambda n: f"admin{n}@test.com")
    is_staff = True
    is_superuser = True


@factory.django.mute_signals(post_save)
class UserProfileFactory(DjangoModelFactory):
    class Meta:
        model = UserProfile
        django_get_or_create = ("user",)

    user = factory.SubFactory(UserFactory, profile=None)
    is_special = False
