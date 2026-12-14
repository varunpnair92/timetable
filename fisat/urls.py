from django.urls import path,include
from .views import allocate_staff, timetable,allotted,delete_allotment,allot_subject_entry,timetableexcel,export_lab_allotments_csv,timetablepdf_combined,dummy_timetable_view,delete_subject_entry_view,show_google_login_page,google_auth_callback,quick_allocate,quick_allocate_bulk,split_allotment_settings_view,quick_delete_staff,get_free_staff,drag_action,transfer_to_staff,undo_last_action, manage_batches, subject_entry_view, get_batch_subjects, get_batch_allotments, palette_allocate, switch_semester, delete_subject_entry_ajax, auto_lab_allotment_view, api_run_auto_lab_allotment, api_clear_all_allotments
from django.contrib.auth import views as auth_views
from .views import logout_view,dashboard_view,get_allotments_by_staff,timetableexcel_combined,download_subject_entries_csv,timetable2, download_timetable_csv,edit_staff_config,apply_ai_allocation,subject_faculty_mapping,staff_subject_count,get_subject_load,get_staff_day_load,download_staff_allotment_csv,subject_wise_allocation,export_final_workload
from .views import upload_document_view, create_document_view, delete_document_view, create_category_view, generate_lab_report_view, bulk_delete_documents_view, download_lab_report_excel
from .views import upload_document_view, create_document_view, delete_document_view, create_category_view, generate_lab_report_view, bulk_delete_documents_view, download_lab_report_excel
from .views import lab_system_configuration_view, download_custom_document_excel, lab_allocation_view, sync_lab_allotment_view


urlpatterns = [
    path('timetable/', timetable, name='timetable'),
    path("timetable2/", timetable2, name="timetable_auto"),

    path('allocate/', allocate_staff, name='allocate'),
    path('allotted/', allotted, name='alloctted_staff'),
    path('delete_entry/<int:entry_id>/', delete_allotment, name='delete_entry'),
    path('drag_action/<str:action>/<int:id1>/<int:id2>/', drag_action, name='drag_action'),
    path('palette_allocate/<int:subject_id>/<int:staff_id>/', palette_allocate, name='palette_allocate'),
    path('transfer_to_staff/<int:entry_id>/<int:staff_id>/', transfer_to_staff, name='transfer_to_staff'),
    path('undo_last_action/', undo_last_action, name='undo_last_action'),
    path('subject/', allot_subject_entry, name='allot_subject_entry'),
    path('labd/',  timetableexcel, name='Lab Download'),
    path('labdfull/',  timetableexcel_combined, name='Lab Download Combined'),
    path('labdfull-pdf/', timetablepdf_combined, name='Lab Download Combined PDF'),
    path('labd2/',  export_lab_allotments_csv, name='Lab Download 2'),
    path("download_staff_allotment/", download_staff_allotment_csv, name="download_staff_allotment"),
    path("download_subject_entries/", download_subject_entries_csv, name="download_subject_entries"),
    path("download-timetable/", download_timetable_csv, name="download_timetable"),
   
		#path('download_all_staff_jpegs/', download_all_staff_jpegs, name='download_all_staff_jpegs'),
		path("subject_wise/", subject_wise_allocation, name="subject_wise_allocation"),



    path('dsubject/', delete_subject_entry_view, name='delete_subject'),
    #path('', show_google_login_page, name='login_page'),  # home page = login
    path('google-auth-callback/', google_auth_callback, name='google_login'),
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout_old/', auth_views.LogoutView.as_view(template_name='login.html'), name='logout'),
    path('logout/', logout_view ,name='logout'),
   path('dashboard/', dashboard_view, name='dashboard'),
   path('get-allotments/', get_allotments_by_staff, name='get_allotments'),

    path('pwd/', auth_views.PasswordChangeView.as_view(
        template_name='password_change.html',
        success_url='/password-change-done/'
    ), name='password_change'),

    path('password-change-done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='password_change_done.html'
    ), name='password_change_done'),

path("allotted/", allotted, name="allotted"),
path("get_free_staff/<int:subject_id>/", get_free_staff, name="get_free_staff"),


    path("quick_allocate/<int:subject_id>/<int:staff_id>/", quick_allocate, name="quick_allocate"),
    path("quick_allocate_bulk/", quick_allocate_bulk, name="quick_allocate_bulk"),
    path("split-allotment-settings/", split_allotment_settings_view, name="split_allotment_settings"),
    path("dummy-timetable/", dummy_timetable_view, name="dummy_timetable"),
path("quick_delete/<int:staff_id>/<int:subject_id>/", quick_delete_staff, name="quick_delete_staff"),
path("edit_config/", edit_staff_config, name="staff_config"),
path('apply_ai_allocation/', apply_ai_allocation, name='apply_ai_allocation'),

    path('staff_subject_count/', staff_subject_count, name='staff_subject_count'),
    path('get_subject_load/<int:staff_id>/<int:subject_id>/', get_subject_load),
    path("staff_day_load/<int:staff_id>/<str:day>/", get_staff_day_load),
    
    path("faculty-mapping/", subject_faculty_mapping, name="subject_faculty_mapping"),
    #excel workload download
    path("export-workload/", export_final_workload,name="workload_excel"),
    path('manage-batches/', manage_batches, name='manage_batches'),
    path('switch-semester/', switch_semester, name='switch_semester'),
    path('subject-entry/', subject_entry_view, name='subject_entry'),
    path('api/batch/<int:batch_id>/subjects/', get_batch_subjects, name='get_batch_subjects'),
    path('api/batch/<int:batch_id>/allotments/', get_batch_allotments, name='get_batch_allotments'),
    path('api/subject_entry/delete/<int:entry_id>/', delete_subject_entry_ajax, name='delete_subject_entry_ajax'),
    path('auto-lab-allotment/', auto_lab_allotment_view, name='auto_lab_allotment'),
    path('api/run-auto-lab-allotment/', api_run_auto_lab_allotment, name='api_run_auto_lab_allotment'),
    path('api/clear-all-allotments/', api_clear_all_allotments, name='api_clear_all_allotments'),
    path('document/upload/', upload_document_view, name='upload_document'),
    path('document/create/', create_document_view, name='create_document'),
    path('document/delete/<int:doc_id>/', delete_document_view, name='delete_document'),
    path('document/bulk-delete/', bulk_delete_documents_view, name='bulk_delete_documents'),
    path('category/create/', create_category_view, name='create_category'),
    path('lab-report/generate/', generate_lab_report_view, name='generate_lab_report'),
    path('lab-report/download-excel/', download_lab_report_excel, name='download_lab_report_excel'),
    path('lab-system-configuration/', lab_system_configuration_view, name='lab_system_configuration'),
    path('download-custom-doc-excel/<int:doc_id>/', download_custom_document_excel, name='download_custom_document_excel'),
    path('lab-allocation/', lab_allocation_view, name='lab_allocation'),
    path('sync-lab-allotment/', sync_lab_allotment_view, name='sync_lab_allotment'),
]
