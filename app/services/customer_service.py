from app.repositories.customer_repository import CustomerRepository


class CustomerAlreadyExistsError(Exception):
    pass


class CustomerService:

    def __init__(self, customer_repository: CustomerRepository):
        self.customer_repository = customer_repository

    def create_customer(self, customer_data: dict):

        existing_customer = self.customer_repository.get_by_email(
            customer_data["email"]
        )

        if existing_customer:
            raise CustomerAlreadyExistsError(
                "A customer with this email already exists."
            )

        return self.customer_repository.create(customer_data)

    def get_customer(self, customer_id: int):

        return self.customer_repository.get_by_id(customer_id)

    def get_all_customers(self):

        return self.customer_repository.get_all()


