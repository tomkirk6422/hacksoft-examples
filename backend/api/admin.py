from django.contrib import admin
from api.models.book import Book
from api.models.category import Category
from api.models.tag import Tag


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = [
        "identifier",
        "name",
        "description",
        "category",
        "created_at",
        "updated_at",
        "created_by_id",
        "updated_by_id",
    ]
    readonly_fields = [
        "created_at",
        "updated_at",
        "created_by_id",
        "updated_by_id",
    ]
    search_fields = ["identifier", "name", "description"]
    filter_horizontal = ["tags"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = [
        "identifier",
        "name",
        "created_at",
        "updated_at",
        "created_by_id",
        "updated_by_id",
    ]
    readonly_fields = [
        "created_at",
        "updated_at",
        "created_by_id",
        "updated_by_id",
    ]
    search_fields = ["identifier", "name"]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = [
        "identifier",
        "name",
        "created_at",
        "updated_at",
        "created_by_id",
        "updated_by_id",
    ]
    readonly_fields = [
        "created_at",
        "updated_at",
        "created_by_id",
        "updated_by_id",
    ]
    search_fields = ["identifier", "name"]