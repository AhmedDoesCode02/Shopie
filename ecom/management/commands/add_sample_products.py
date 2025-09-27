from django.core.management.base import BaseCommand
from ecom.models import Product

class Command(BaseCommand):
    help = 'Add sample products to the database'

    def handle(self, *args, **options):
        # Sample products data
        sample_products = [
            {
                'name': 'Wireless Headphones',
                'price': 99,
                'description': 'High-quality wireless headphones with noise cancellation'
            },
            {
                'name': 'Smart Watch',
                'price': 199,
                'description': 'Feature-rich smartwatch with health monitoring'
            },
            {
                'name': 'Laptop Backpack',
                'price': 49,
                'description': 'Durable laptop backpack with multiple compartments'
            },
            {
                'name': 'Bluetooth Speaker',
                'price': 79,
                'description': 'Portable Bluetooth speaker with excellent sound quality'
            },
            {
                'name': 'Phone Case',
                'price': 25,
                'description': 'Protective phone case with stylish design'
            },
            {
                'name': 'USB-C Cable',
                'price': 15,
                'description': 'Fast charging USB-C cable, 6ft length'
            }
        ]

        # Create products if they don't exist
        created_count = 0
        for product_data in sample_products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults={
                    'price': product_data['price'],
                    'description': product_data['description']
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created product: {product.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Product already exists: {product.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully added {created_count} new products!')
        )