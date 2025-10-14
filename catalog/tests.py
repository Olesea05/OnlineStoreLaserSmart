from django.test import TestCase
from django.db import IntegrityError
from decimal import Decimal
from .models import Category, Product, Collection


class CategoryModelTest(TestCase):
    """Tests for Category model"""
    
    def setUp(self):
        """Set up test data"""
        self.parent_category = Category.objects.create(
            name="Parent Category",
            slug="parent-category"
        )
        self.child_category = Category.objects.create(
            name="Child Category", 
            slug="child-category",
            parent=self.parent_category
        )
    
    def test_category_creation(self):
        """Test category creation"""
        category = Category.objects.create(
            name="Test Category",
            slug="test-category"
        )
        self.assertEqual(category.name, "Test Category")
        self.assertEqual(category.slug, "test-category")
        self.assertIsNone(category.parent)
        self.assertTrue(category.created_at)
    
    def test_category_str_method(self):
        """Test category string representation"""
        self.assertEqual(str(self.parent_category), "Parent Category")
    
    def test_category_parent_child_relationship(self):
        """Test parent-child relationship"""
        self.assertEqual(self.child_category.parent, self.parent_category)
        self.assertIn(self.child_category, self.parent_category.children.all())
    
    def test_category_slug_unique(self):
        """Test slug uniqueness constraint"""
        with self.assertRaises(IntegrityError):
            Category.objects.create(
                name="Another Category",
                slug="parent-category"  # Duplicate slug
            )


class ProductModelTest(TestCase):
    """Tests for Product model"""
    
    def setUp(self):
        """Set up test data"""
        self.category = Category.objects.create(
            name="Test Category",
            slug="test-category"
        )
        self.product = Product.objects.create(
            category=self.category,
            name="Test Product",
            slug="test-product",
            description="Test product description",
            price=Decimal('99.99'),
            stock=10
        )
    
    def test_product_creation(self):
        """Test product creation"""
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.slug, "test-product")
        self.assertEqual(self.product.price, Decimal('99.99'))
        self.assertEqual(self.product.stock, 10)
        self.assertTrue(self.product.available)  # Default is True
        self.assertEqual(self.product.category, self.category)
    
    def test_product_str_method(self):
        """Test product string representation"""
        self.assertEqual(str(self.product), "Test Product")
    
    def test_product_category_relationship(self):
        """Test product-category relationship"""
        self.assertEqual(self.product.category, self.category)
        self.assertIn(self.product, self.category.products.all())
    
    def test_product_default_values(self):
        """Test default field values"""
        product = Product.objects.create(
            category=self.category,
            name="Product with defaults",
            slug="product-defaults",
            price=Decimal('50.00')
        )
        self.assertTrue(product.available)
        self.assertEqual(product.stock, 0)
        self.assertIsNone(product.description)
        self.assertFalse(product.image)  # ImageField returns ImageFieldFile, check if it's falsy
    
    def test_product_slug_unique(self):
        """Test product slug uniqueness"""
        with self.assertRaises(IntegrityError):
            Product.objects.create(
                category=self.category,
                name="Another Product",
                slug="test-product",  # Duplicate slug
                price=Decimal('25.00')
            )
    
    def test_product_price_validation(self):
        """Test product price field"""
        product = Product.objects.create(
            category=self.category,
            name="Expensive Product",
            slug="expensive-product",
            price=Decimal('9999999.99')  # Max digits test
        )
        self.assertEqual(product.price, Decimal('9999999.99'))
    
    def test_product_availability_toggle(self):
        """Test product availability can be toggled"""
        self.assertTrue(self.product.available)
        self.product.available = False
        self.product.save()
        self.assertFalse(self.product.available)


class CollectionModelTest(TestCase):
    """Tests for Collection model"""
    
    def setUp(self):
        """Set up test data"""
        self.category = Category.objects.create(
            name="Category",
            slug="category"
        )
        self.product1 = Product.objects.create(
            category=self.category,
            name="Product 1",
            slug="product-1",
            price=Decimal('10.00')
        )
        self.product2 = Product.objects.create(
            category=self.category,
            name="Product 2", 
            slug="product-2",
            price=Decimal('20.00')
        )
        self.collection = Collection.objects.create(
            name="Popular Products",
            slug="popular"
        )
    
    def test_collection_creation(self):
        """Test collection creation"""
        self.assertEqual(self.collection.name, "Popular Products")
        self.assertEqual(self.collection.slug, "popular")
    
    def test_collection_str_method(self):
        """Test collection string representation"""
        self.assertEqual(str(self.collection), "Popular Products")
    
    def test_collection_products_relationship(self):
        """Test collection-products many-to-many relationship"""
        self.collection.products.add(self.product1, self.product2)
        
        self.assertEqual(self.collection.products.count(), 2)
        self.assertIn(self.product1, self.collection.products.all())
        self.assertIn(self.product2, self.collection.products.all())
        
        # Test reverse relationship
        self.assertIn(self.collection, self.product1.collections.all())
        self.assertIn(self.collection, self.product2.collections.all())
    
    def test_collection_slug_unique(self):
        """Test collection slug uniqueness"""
        with self.assertRaises(IntegrityError):
            Collection.objects.create(
                name="Another Collection",
                slug="popular"  # Duplicate slug
            )
    
    def test_collection_empty_products(self):
        """Test collection can exist without products"""
        empty_collection = Collection.objects.create(
            name="Empty Collection",
            slug="empty"
        )
        self.assertEqual(empty_collection.products.count(), 0)
    
    def test_collection_add_remove_products(self):
        """Test adding and removing products from collection"""
        # Add products
        self.collection.products.add(self.product1)
        self.assertEqual(self.collection.products.count(), 1)
        
        # Add another product
        self.collection.products.add(self.product2)
        self.assertEqual(self.collection.products.count(), 2)
        
        # Remove a product
        self.collection.products.remove(self.product1)
        self.assertEqual(self.collection.products.count(), 1)
        self.assertNotIn(self.product1, self.collection.products.all())
        self.assertIn(self.product2, self.collection.products.all())
