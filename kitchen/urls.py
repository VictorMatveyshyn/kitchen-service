from django.urls import path

from kitchen.views import (
    index,
    # CarListView,
    # CarDetailView,
    # CarCreateView,
    # CarUpdateView,
    # CarDeleteView,
    # car_assign_driver,
    CookListView,
    CookCreateView,
    CookDetailView,
    CookUpdateView,
    CookDeleteView,
    DishTypeListView,
    DishTypeCreateView,
    DishTypeUpdateView,
    DishTypeDeleteView,
    IngredientListView,
    IngredientCreateView,
    IngredientUpdateView,
    IngredientDeleteView,
)

urlpatterns = [
    path("", index, name="index"),
    path(
        "dishtype/",
        DishTypeListView.as_view(),
        name="dishtype-list",
    ),
    path(
        "dishtype/create/",
        DishTypeCreateView.as_view(),
        name="dishtype-create",
    ),
    path(
        "dishtype/<int:pk>/update/",
        DishTypeUpdateView.as_view(),
        name="dishtype-update",
    ),
    path(
        "dishtype/<int:pk>/delete/",
        DishTypeDeleteView.as_view(),
        name="dishtype-delete",
    ),
    path(
        "ingredient/",
        IngredientListView.as_view(),
        name="ingredient-list",
    ),
    path(
        "ingredient/create/",
        IngredientCreateView.as_view(),
        name="ingredient-create",
    ),
    path(
        "ingredient/<int:pk>/update/",
        IngredientUpdateView.as_view(),
        name="ingredient-update",
    ),
    path(
        "ingredient/<int:pk>/delete/",
        IngredientDeleteView.as_view(),
        name="ingredient-delete",
    ),
    # path("cars/", CarListView.as_view(), name="car-list"),
    # path("cars/<int:pk>/", CarDetailView.as_view(), name="car-detail"),
    # path("cars/create/", CarCreateView.as_view(), name="car-create"),
    # path("cars/<int:pk>/update/", CarUpdateView.as_view(), name="car-update"),
    # path("cars/<int:pk>/delete/", CarDeleteView.as_view(), name="car-delete"),
    # path("cars/<int:car_id>/<int:driver_id>/assign/",
    #      car_assign_driver, name="car-assign"),
    path("cooks/", CookListView.as_view(), name="cook-list"),
    path("cooks/create/", CookCreateView.as_view(), name="cook-create"),
    # path(
    #     "drivers/license/<int:pk>/",
    #     DriverLicenseUpdateView.as_view(), name="driver-update"
    # ),
    path(
        "cooks/<int:pk>/", CookDetailView.as_view(), name="cook-detail"
    ),
    path(
        "cooks/<int:pk>/delete/",
        CookDeleteView.as_view(),
        name="cook-delete"
    ),
    path(
        "cooks/<int:pk>/update/",
        CookUpdateView.as_view(),
        name="cook-update",
    ),
]

app_name = "kitchen"
