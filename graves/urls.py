from django.urls import path
from . import views

app_name = "graves"

urlpatterns = [
    path("", views.home, name="home"),
    path("uputstva/", views.guide_center, name="guide_center"),
    path(
        "uputstva/unos-groba/",
        views.grave_entry_guide,
        name="grave_entry_guide",
    ),
    path(
        "uputstva/fotografisanje/",
        views.photography_guide,
        name="photography_guide",
    ),
    path(
        "uputstva/urednicki-rad/",
        views.editor_guide,
        name="editor_guide",
    ),
    path(
        "uputstva/strucna-klasifikacija/",
        views.expert_classification_guide,
        name="expert_classification_guide",
    ),
    path("groblja/", views.cemetery_list, name="cemetery_list"),
    path("groblja/predlozi/", views.propose_cemetery, name="propose_cemetery",),
    path("groblja/prijedlog-poslan/", views.cemetery_proposal_success, name="cemetery_proposal_success",),
    path("groblja/<int:pk>/", views.cemetery_detail, name="cemetery_detail"),
    path("grobovi/<int:pk>/", views.grave_detail, name="grave_detail"),
    path("pretraga/", views.search, name="search"),
    path("dodaj-grob/", views.add_grave, name="add_grave"),
    path("grobovi/<int:pk>/dodaj-osobu/", views.add_person, name="add_person",),
    path("moji-grobovi/", views.my_graves, name="my_graves"),
    path("api/cemetery-location/<int:pk>/", views.cemetery_location_api, name="cemetery_location_api",),
    path("moj-profil/", views.profile, name="profile"),
    path("grobovi/<int:pk>/predlozi-izmjenu/",views.suggest_grave_edit,name="suggest_grave_edit",),
    path("osoba/<int:pk>/predlozi-izmjenu/", views.suggest_person_edit, name="suggest_person_edit",),
    path("statistika/", views.statistics, name="statistics"),
    path("osobe/",views.person_list,name="person_list"),
    path("grobovi/<int:pk>/komentar/",views.add_comment,name="add_comment",),
    path("prezimena/", views.surname_list, name="surname_list"),
    path("prezimena/<str:last_name>/", views.surname_detail, name="surname_detail"),
    path("doprinosi/",views.contributors,name="contributors",),
    path("grobovi/<int:pk>/prijavi-problem/",views.report_problem,name="report_problem",),
    path("fotografije/<int:pk>/ocr/",views.photo_ocr,name="photo_ocr",),
    path("persons/add/", views.choose_grave_for_person, name="choose_grave_for_person",),
    path("grob/<int:pk>/predlozi-lokaciju/", views.suggest_grave_location, name="suggest_grave_location", ),
    path("ocr/inscription/",views.ocr_inscription,name="ocr_inscription",),
]
