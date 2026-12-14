from datetime import datetime
from uuid import UUID

from tests.unit.api import TestCase


class TestSignUp(TestCase):
    def set_up(self):
        super().set_up()

        self.database = self.get_database()

    def test_create_user(self):
        payload = {
            'name': 'Obi-Wan',
            'lastName': 'Kenobi',
            'email': 'obiwan@masterjedi.com',
            'password': 'P4ssword'
        }

        result = self.simulate_post('/api/v1/sign-up', json=payload)

        self.assert_that(result.status_code).is_equal_to(201)
        self.assert_that(result.json) \
            .contains_only('id', 'name', 'lastName', 'email', 'createdAt', 'updatedAt')
        self.assert_that(result.json['name']).is_equal_to(payload['name'])
        self.assert_that(result.json['lastName']).is_equal_to(payload['lastName'])
        self.assert_that(result.json['email']).is_equal_to(payload['email'])

        user = self.wait_for(
            self.database
                .users
                .find_by_id(UUID(result.json['id']))
        )

        self.assert_that(user.is_password_match(payload['password'])).is_true()
        self.assert_that(datetime.fromisoformat(result.json['createdAt'])).is_not_none()
        self.assert_that(datetime.fromisoformat(result.json['updatedAt'])).is_not_none()

    def test_create_user_rejects_duplicate_email(self):
        payload = {
            'name': 'Obi-Wan',
            'lastName': 'Kenobi',
            'email': 'obiwan@masterjedi.com',
            'password': 'P4ssword'
        }

        self.assert_that(
            self.simulate_post('/api/v1/sign-up', json=payload).status_code
        ).is_equal_to(201)

        result = self.simulate_post('/api/v1/sign-up', json=payload)

        self.assert_that(result.status_code).is_equal_to(409)
        self.assert_that(result.json['code']).is_equal_to('EMAIL_ALREADY_USED')

    def test_create_user_rejects_missing_fields(self):
        result = self.simulate_post('/api/v1/sign-up', json={'name': 'Obi-Wan'})

        self.assert_that(result.status_code).is_equal_to(400)
