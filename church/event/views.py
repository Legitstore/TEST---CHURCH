from django.shortcuts import render, redirect, get_object_or_404
from member.forms import SignUpForm, CustomLoginForm
from .models import *
from .forms import *
from django.template.loader import render_to_string
from django.http import JsonResponse, HttpResponseNotFound
from django.contrib import messages
from django.contrib import messages as django_messages
from django.utils import timezone
from django.utils.timezone import now
from datetime import timedelta
from django.contrib.admin.views.decorators import staff_member_required
from member.models import Profile
from django.db.models import Q
from itertools import chain

# Create your views here.

# !================ HOME FUNCTIONS =================

def index(request):
    signup_form = SignUpForm()
    login_form = CustomLoginForm()
    carousel_items = CarouselItem.objects.all()
    return render(request, 'event/index.html', locals())


def edit_carousel_item(request, pk):
    # Ensure the user is authenticated
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        item = CarouselItem.objects.get(pk=pk)
    except CarouselItem.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    

    else:
        item = get_object_or_404(CarouselItem, pk=pk)

        if request.method == 'POST':
            form = CarouselItemForm(request.POST, request.FILES, instance=item)
            if form.is_valid():
                form.save()
                messages.success(request, "Update Successfully!")
                return redirect('index') 
        else:
            form = CarouselItemForm(instance=item)

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/edit_carous.html', {
                'form': form,
                'item': item,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/edit_carous.html', {
            'form': form,
            'item': item,
        })


def delete_carousel_item(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        item = CarouselItem.objects.get(pk=pk)
    except CarouselItem.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)

    else:
        item = get_object_or_404(CarouselItem, pk=pk)
        if request.method == 'POST':
            item.delete()
            messages.success(request, "Deleted Successfully!")
            return redirect('index')  
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_carous.html', {
                'item': item,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_carous.html', {
            'item': item,
        })


# ?================ ABOUT FUNCTIONS =================
def about(request):
    posts = AboutPost.objects.all()
    about_form = AboutPostForm()

    signup_form = SignUpForm()
    login_form = CustomLoginForm()

    elders = ChurchMember.objects.filter(title__in=["Elder", "Deacon"])
    pastors = ChurchMember.objects.filter(title__in=["Pastor", "Assistant Pastor", "Resident Pastor"])
    return render(request, 'event/about.html', locals())


def edit_post(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
     # if the page is not valid display 404 error message
    try:
        posts = AboutPost.objects.get(pk=pk)
    except AboutPost.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        posts = get_object_or_404(AboutPost, pk=pk)

        if request.method == 'POST':
            about_form = AboutPostForm(request.POST, instance=posts)
            if about_form.is_valid():
                about_form.save()
                print("messages =", messages, type(messages))
                messages.success(request, "Update Successfully!")
                return redirect('about') 
        else:
            about_form = AboutPostForm(instance=posts)

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/edit_post.html', {
                'about_form': about_form,
                'posts': posts,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/edit_post.html', {
            'about_form': about_form,
            'posts': posts,
        })




def delete_post(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        item = AboutPost.objects.get(pk=pk)
    except AboutPost.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        item = get_object_or_404(AboutPost, pk=pk)
        if request.method == 'POST':
            item.delete()
            messages.success(request, "Deleted Successfully!")
            return redirect(request.META.get('HTTP_REFERER'))

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_post.html', {
                'item': item,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_post.html', {
            'item': item,
        })



# ?================ MINISTRY FUNCTIONS =================
def ministry(request):
    signup_form = SignUpForm()
    login_form = CustomLoginForm()
    return render(request, 'event/ministry.html', locals())


# ?================ MEDIA CENTER FUNCTIONS =================
def media_center(request):
    all_series = SermonSeries.objects.prefetch_related('sermons').order_by('-date')
    videos = TubeVideoSermon.objects.all()
    
    signup_form = SignUpForm()
    login_form = CustomLoginForm()
    return render(request, 'event/media_center.html', locals())


def edit_series(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        series = SermonSeries.objects.get(pk=pk)
    except SermonSeries.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        series = get_object_or_404(SermonSeries, pk=pk)
        if request.method == 'POST':
            series_form = SermonSeriesForm(request.POST, request.FILES, instance=series)
            if series_form.is_valid():
                series_form.save()
                messages.success(request, "Sermon Series Update Successfully!")
                return JsonResponse({'success': True})
        else:
            series_form = SermonSeriesForm(instance=series)
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/edit_series.html', {
                'series_form': series_form,
                'series': series,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/edit_series.html', {
            'series_form': series_form,
            'series': series,
        })



def delete_series(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        series = SermonSeries.objects.get(pk=pk)
    except SermonSeries.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        series = get_object_or_404(SermonSeries, pk=pk)
        if request.method == 'POST':
            series.delete()
            messages.success(request, "Sermon Series Deleted Successfully!")
            return redirect(request.META.get('HTTP_REFERER'))

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_series.html', {
                'series': series,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_series.html', {
            'series': series,
        })


def edit_audio(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        audio = AudioSermon.objects.get(pk=pk)
    except AudioSermon.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        audio = get_object_or_404(AudioSermon, pk=pk)

        if request.method == 'POST':
            audio_form = AudioSermonForm(request.POST, request.FILES, instance=audio)
            if audio_form.is_valid():
                audio_form.save()
                messages.success(request, "Sermon Audio Update Successfully!")
                return JsonResponse({'success': True})
        else:
            audio_form = AudioSermonForm(instance=audio)

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/edit_audio.html', {
                'audio_form': audio_form,
                'audio': audio,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/edit_audio.html', {
            'audio_form': audio_form,
            'audio': audio,
        })

def delete_audio(request, pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        audio = AudioSermon.objects.get(pk=pk)
    except AudioSermon.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        audio = get_object_or_404(AudioSermon, pk=pk)
        if request.method == 'POST':
            audio.delete()
            messages.success(request, "Sermon Audio Deleted Successfully!")
            return redirect(request.META.get('HTTP_REFERER'))
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_audio.html', {
                'audio': audio,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_audio.html', {
            'audio': audio,
        })


def edit_tube(request, pk):
    
    # Ensure the user is authenticated and is a superuser
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        tube = TubeVideoSermon.objects.get(pk=pk)
    except TubeVideoSermon.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        tube = get_object_or_404(TubeVideoSermon, pk=pk)
        if request.method == 'POST':
            tube_form = VideoSermonForm(request.POST, request.FILES, instance=tube)
            if tube_form.is_valid():
                tube_form.save()
                messages.success(request, "Sermon Video Update Successfully!")
                return JsonResponse({'success': True})
        else:
            tube_form = VideoSermonForm(instance=tube)

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/edit_tube.html', {
                'tube_form': tube_form,
                'tube': tube,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/edit_tube.html', {
            'tube_form': tube_form,
            'tube': tube,
        })


def delete_tube(request, pk):
    
    # Ensure the user is authenticated and is a superuser
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        tube = TubeVideoSermon.objects.get(pk=pk)
    except TubeVideoSermon.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        tube = get_object_or_404(TubeVideoSermon, pk=pk)
        if request.method == 'POST':
            tube.delete()
            messages.success(request, "Sermon Video Deleted Successfully!")
            return redirect(request.META.get('HTTP_REFERER'))

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_tube.html', {
                'tube': tube,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_tube.html', {
            'tube': tube,
        })
    




# ?================ DASHBOARD FUNCTIONS =================


def dashboard(request):
    if request.user.is_authenticated: 
        two_weeks_ago = timezone.now() - timedelta(weeks=2)
        new_converts = ChurchMember.objects.filter(created_at__gte=two_weeks_ago)
        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        ) 
        notify_count = Notification.objects.filter(is_read=False).count()
        notify_counts = Notification.objects.all().count()

        total_visits = VisitorLog.objects.count()
        
        all_members = ChurchMember.objects.all().count()  

        context = {
            'new_converts': new_converts,
            'contact_unseen': contact_unseen,
            'notify_count': notify_count,
            'notify_counts': notify_counts,
            'total_visits': total_visits,
            'all_members': all_members,
        }
        return render(request, 'event/dashboard.html', context)
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')




# ?================ ALL FORMS FUNCTIONS =================
def forms_view(request):
    if request.user.is_authenticated:   
        carousel_form = CarouselItemForm()
        about_form = AboutPostForm()
        audio_form = AudioSermonForm()
        series_form = SermonSeriesForm()
        tube_form = VideoSermonForm()
        member_form = ChurchMemberForm()

        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        ) 
        notify_count = Notification.objects.filter(is_read=False).count()  

        
        if request.method == 'POST':
            # print("POST data:", request.POST)
            if 'submit_carousel' in request.POST:
                carousel_form = CarouselItemForm(request.POST, request.FILES)
                if carousel_form.is_valid():
                    carousel_form.save()
                    messages.success(request, "Posted Successfully!")
                    return redirect('forms_view')
                
            elif 'submit_about' in request.POST:
                about_form = AboutPostForm(request.POST)
                if about_form.is_valid():
                    about_form.save()
                    messages.success(request, "Posted Successfully!")
                    return redirect('forms_view')
                
            elif 'submit_series' in request.POST:
                series_form = SermonSeriesForm(request.POST, request.FILES)
                if series_form.is_valid():
                    series_form.save()
                    messages.success(request, "Posted Successfully!")
                    return redirect('forms_view')
                
            elif 'submit_audio' in request.POST:
                audio_form = AudioSermonForm(request.POST, request.FILES)
                if audio_form.is_valid():
                    audio_form.save()
                    messages.success(request, "Posted Successfully!")
                    return redirect('forms_view')
                
            elif 'submit_youtube' in request.POST:
                tube_form = VideoSermonForm(request.POST, request.FILES)
                if tube_form.is_valid():
                    tube_form.save()
                    messages.success(request, "Posted Successfully!")
                    return redirect('forms_view')
            
            elif 'submit_member' in request.POST:
                member_form = ChurchMemberForm(request.POST, request.FILES)
                if member_form.is_valid():
                    member_form.save()
                    messages.success(request, "Posted Successfully!")
                    return redirect('forms_view')

        

        context = {
            'carousel_form': carousel_form,
            'about_form': about_form,
            'series_form': series_form,
            'audio_form': audio_form,
            'tube_form': tube_form,
            'member_form': member_form,
            'contact_unseen': contact_unseen,
            'notify_count': notify_count,
            'total_unseen': notify_count,
        }
        return render(request, 'dashboard/forms.html', context)
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')




# ?================ PASTORS FUNCTIONS =================
def pastors(request):
    if request.user.is_authenticated:  
        # 👇 Filter Pastors and Assistant Pastors
        pastors = ChurchMember.objects.filter(title__in=["Pastor", "Assistant Pastor", "Resident Pastor"])
        pastor_count = pastors.count()

        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        )

        notify_count = Notification.objects.filter(is_read=False).count()   
        context ={
            'pastors': pastors,
            'pastor_count': pastor_count,
            'contact_unseen': contact_unseen,
            'notify_count': notify_count,
            'total_unseen': notify_count,
        }
        return render(request, 'dashboard/pastors.html', context)
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')


# ?================ NOTIFICATION FUNCTIONS =================

def notifications(request):
    if request.user.is_authenticated:  
        all_notifications = Notification.objects.order_by('-created_at')
        notify_count = Notification.objects.filter(is_read=False).count()  # Count unread
        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        )
        return render(request, 'dashboard/notifications.html', {
            'all_notifications': all_notifications,
            'contact_unseen': contact_unseen,
            'notify_count': notify_count,
            'total_unseen': notify_count,
        })
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')


def mark_notification_read(request, notification_id):
    note = get_object_or_404(Notification, id=notification_id)
    note.is_read = True
    note.save()
    return redirect(note.get_link())

def delete_note(request, pk):
    # Ensure the user is authenticated and is a superuser
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        note = Notification.objects.get(pk=pk)
    except Notification.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        note = get_object_or_404(Notification, pk=pk)
        if request.method == 'POST':
            note.delete()
            messages.success(request, " details have been updated successfully!")
            return redirect(request.META.get('HTTP_REFERER'))
            
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_note.html', {
                'note': note,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_note.html', {
            'note': note,
        })
# ?================ WORKS FUNCTIONS =================

def workers(request):
    if request.user.is_authenticated:  
        workers = ChurchMember.objects.filter(is_worker=True)
        worker_count = workers.count()

        # Real contact unseen count
        # contact_unseen = Contact.objects.filter(seen=False).count()
        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        )

        # Notification unseen count (MAIN one)
        notify_count = Notification.objects.filter(is_read=False).count()

        return render(request, 'dashboard/workers.html', {
            'workers': workers,
            'worker_count': worker_count,
            'contact_unseen': contact_unseen,  
            'notify_count': notify_count,      
            'total_unseen': notify_count,      
        })
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')

# ?================ MESSAGES FUNCTIONS =================
def group_by_sender():
    return Contact.objects.order_by('-created_at').values('name', 'phone').distinct()


def group_by_day(messages):
    today = now().date()
    grouped = {'Today': [], 'Yesterday': [], 'Earlier': []}
    for msg in messages:
        msg_date = msg.created_at.date()
        if msg_date == today:
            grouped['Today'].append(msg)
        elif msg_date == today - timedelta(days=1):
            grouped['Yesterday'].append(msg)
        else:
            grouped['Earlier'].append(msg)
    return grouped



def message_view(request):
    if request.user.is_authenticated:  
        notify_count = Notification.objects.filter(is_read=False).count() 
        senders_raw = Contact.objects.values('name', 'phone').distinct()
        senders = []
        for s in senders_raw:
            phone = s['phone'] or f"_no_phone_{s['name'].replace(' ', '_')}"
            senders.append({'name': s['name'], 'phone': phone})

        latest_messages = []
        contact_unseen = 0
    
        for sender in senders:
            name = sender['name']
            phone = sender['phone']

            # Get latest message
            latest = Contact.objects.filter(name=name, phone=phone).order_by('-created_at').first()

            if latest:
                # Count only UNSEEN messages
                unseen_count = Contact.objects.filter(name=name, phone=phone, seen=False).count()
                latest.unseen_count = unseen_count

                contact_unseen += unseen_count
                latest_messages.append(latest)

         # ===== PRAYER REQUESTS =====
        prayers_raw = PrayerRequest.objects.values('name', 'phone').distinct()
        for p in prayers_raw:
            phone = p['phone'] or f"_no_phone_{p['name'].replace(' ', '_')}"
            latest = PrayerRequest.objects.filter(name=p['name'], phone=phone).order_by('-created_at').first()
            if latest:
                unseen_count = PrayerRequest.objects.filter(name=p['name'], phone=phone, seen=False).count()
                latest.unseen_count = unseen_count
                contact_unseen += unseen_count
                latest_messages.append(latest)

        # Sort after loop
        latest_messages.sort(key=lambda x: x.created_at, reverse=True)

        # ✅ NOW OUTSIDE LOOP
        return render(request, 'dashboard/messages.html', {
            'latest_messages': latest_messages,
            'contact_unseen': contact_unseen,
            'notify_count': notify_count,
        })

    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')


def delete_message(request, pk):
    # Ensure the user is authenticated and is a superuser
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        test_messages = Contact.objects.get(pk=pk)
    except Contact.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        test_messages = get_object_or_404(Contact, pk=pk)
        if request.method == 'POST':
            test_messages.delete()
            messages.success(request, "Message deleted successfully!")
            return redirect(request.META.get('HTTP_REFERER'))
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_message.html', {
                'test_messages': test_messages,
            }, request=request)
            return JsonResponse({'html': html})
        return render(request, 'update/delete_message.html', {
            'test_messages': test_messages,
        })
# ======== ORIGINAL ====== 

# def thread_ajax_view(request, phone):
#     thread = Contact.objects.filter(phone=phone).order_by('-created_at')

#     # Get unseen IDs before updating
#     unseen_ids = list(thread.filter(seen=False).values_list('id', flat=True))
#     if unseen_ids:
#         Contact.objects.filter(id__in=unseen_ids).update(seen=True)

#         # Mark related notifications as read
#         contact_type = ContentType.objects.get_for_model(Contact)
#         Notification.objects.filter(
#             content_type=contact_type,
#             object_id__in=unseen_ids
#         ).update(is_read=True)

#     grouped = group_by_day(thread)
#     html = render_to_string('dashboard/partial/thread_partial.html', {
#         'grouped': grouped,
#         'sender': phone,
#     })

#     return JsonResponse({'html': html})


def thread_ajax_view(request, phone):
    # Fetch from both models
    contact_thread = Contact.objects.filter(phone=phone).order_by('-created_at')
    prayer_thread = PrayerRequest.objects.filter(phone=phone).order_by('-created_at')

    # Merge and sort
    combined_thread = sorted(
        chain(contact_thread, prayer_thread),
        key=lambda x: x.created_at,
        reverse=True
    )

    # ===== Mark unseen Contact messages as seen =====
    unseen_contact_ids = list(contact_thread.filter(seen=False).values_list('id', flat=True))
    if unseen_contact_ids:
        Contact.objects.filter(id__in=unseen_contact_ids).update(seen=True)
        contact_type = ContentType.objects.get_for_model(Contact)
        Notification.objects.filter(
            content_type=contact_type,
            object_id__in=unseen_contact_ids
        ).update(is_read=True)

    # ===== Mark unseen Prayer Requests as seen =====
    unseen_prayer_ids = list(prayer_thread.filter(seen=False).values_list('id', flat=True))
    if unseen_prayer_ids:
        PrayerRequest.objects.filter(id__in=unseen_prayer_ids).update(seen=True)
        prayer_type = ContentType.objects.get_for_model(PrayerRequest)
        Notification.objects.filter(
            content_type=prayer_type,
            object_id__in=unseen_prayer_ids
        ).update(is_read=True)

    grouped = group_by_day(combined_thread)
    html = render_to_string('dashboard/partial/thread_partial.html', {
        'grouped': grouped,
        'sender': phone,
    })

    return JsonResponse({'html': html})


# ======== ORIGINAL ====== 


# def mark_as_seen(request, phone):
#     if request.method != "POST":
#         return JsonResponse({'status': 'invalid method'}, status=400)

#     # Get unseen IDs before update
#     unseen_ids = list(Contact.objects.filter(phone=phone, seen=False).values_list('id', flat=True))
#     if unseen_ids:
#         Contact.objects.filter(id__in=unseen_ids).update(seen=True)

#         # Mark related notifications as read
#         contact_type = ContentType.objects.get_for_model(Contact)
#         Notification.objects.filter(
#             content_type=contact_type,
#             object_id__in=unseen_ids
#         ).update(is_read=True)

#     return JsonResponse({'status': 'success'})



def mark_as_seen(request, phone):
    if request.method != "POST":
        return JsonResponse({'status': 'invalid method'}, status=400)

    # ===== Mark Contact messages as seen =====
    unseen_contact_ids = list(Contact.objects.filter(phone=phone, seen=False).values_list('id', flat=True))
    if unseen_contact_ids:
        Contact.objects.filter(id__in=unseen_contact_ids).update(seen=True)
        contact_type = ContentType.objects.get_for_model(Contact)
        Notification.objects.filter(
            content_type=contact_type,
            object_id__in=unseen_contact_ids
        ).update(is_read=True)

    # ===== Mark Prayer Requests as seen =====
    unseen_prayer_ids = list(PrayerRequest.objects.filter(phone=phone, seen=False).values_list('id', flat=True))
    if unseen_prayer_ids:
        PrayerRequest.objects.filter(id__in=unseen_prayer_ids).update(seen=True)
        prayer_type = ContentType.objects.get_for_model(PrayerRequest)
        Notification.objects.filter(
            content_type=prayer_type,
            object_id__in=unseen_prayer_ids
        ).update(is_read=True)

    return JsonResponse({'status': 'success'})

# ?================ ALL MEMBERS  FUNCTIONS =================
def all_members(request):
    if request.user.is_authenticated:  
        all_members = ChurchMember.objects.all() 
        member_count = all_members.count()
        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        ) 
        notify_count = Notification.objects.filter(is_read=False).count()   
        context = {
            'all_members': all_members,
            'member_count': member_count,
            'notify_count': notify_count,
            'contact_unseen': contact_unseen,
            'total_unseen': notify_count,
        }
        return render(request, 'dashboard/all_members.html', context)
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')

def edit_member(request, pk):
    # Ensure the user is authenticated and is a superuser
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    

    # if the page is not valid display 404 error message
    try:
        member = ChurchMember.objects.get(pk=pk)
    except ChurchMember.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        member = get_object_or_404(ChurchMember, pk=pk)
        if request.method == 'POST':
            member_form = ChurchMemberForm(request.POST, request.FILES, instance=member)
            if member_form.is_valid():
                member_form.save()
                messages.success(request, f"{member.first_name} details have been updated successfully!")

                return redirect(request.META.get('HTTP_REFERER'))
        else:
            member_form = ChurchMemberForm(instance=member)
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/edit_member.html', {
                'member_form': member_form,
                'member': member,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/edit_member.html', {
            'member_form': member_form,
            'member': member,
        })

def delete_member(request, pk):
    # Ensure the user is authenticated and is a superuser
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')
    
    # if the page is not valid display 404 error message
    try:
        member = ChurchMember.objects.get(pk=pk)
    except ChurchMember.DoesNotExist:
        html = render_to_string('404.html', request=request)
        return HttpResponseNotFound(html)
    
    else:
        member = get_object_or_404(ChurchMember, pk=pk)
        if request.method == 'POST':
            member.delete()
            messages.success(request, f"{member.first_name} details have been updated successfully!")
            return redirect(request.META.get('HTTP_REFERER'))
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            html = render_to_string('update/delete_member.html', {
                'member': member,
            }, request=request)
            return JsonResponse({'html': html})
        
        return render(request, 'update/delete_member.html', {
            'member': member,
        })




# ?================ NEW CONVERTS FUNCTIONS =================
def new_converts(request):
    if request.user.is_authenticated: 
        new_members = ChurchMember.objects.filter(created_at__gte=timezone.now() - timedelta(days=30))
        member_count = new_members.count()

        contact_unseen = (
            Contact.objects.filter(seen=False).count() +
            PrayerRequest.objects.filter(seen=False).count()
        ) 
        notify_count = Notification.objects.filter(is_read=False).count()   
        context = {
            'new_members': new_members,
            'member_count': member_count,
            'contact_unseen': contact_unseen,
            'notify_count': notify_count,
            'total_unseen': notify_count,
        }  
        return render(request, 'dashboard/new_converts.html', context)
    else:
        messages.info(request, 'You do not have permission to access the page.')
        return redirect('index')


# ?================ CONTACT FUNCTIONS =================
def contact(request):
    con_form = ContactForm(request.POST or None)
    if request.method == 'POST':
        con_form =  ContactForm(request.POST)
        if con_form.is_valid():
            con_form.save()
            print("messages =", messages, type(messages))
            messages.success(request, 'Thank you for contacting us.')
            return redirect('contact')
        else:
            messages.error(request, 'Please correct the errors below.')
   
    return render(request, 'event/contact.html', locals())


# ?================ ONLINE GIVING FUNCTIONS =================
def online_giving(request):
    return render(request, 'event/giving.html', locals())


# ?================ SEARCH FUNCTIONS =================

def search(request):
    total_unseen = Contact.objects.filter(seen=False).count()
    notify_count = Notification.objects.filter(is_read=False).count() 

    # Initialize search query and results
    search_query = ''
    # Search ChurchMember
    church_mem_results = []
    # Search Contact
    contact_results = []

    if request.method == 'POST' and 'search_form' in request.POST:
        search_query = request.POST.get('search', '').strip()

        if search_query:

            # Search ChurchMember
            church_mem_results = ChurchMember.objects.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(title__icontains=search_query) |
                Q(phone__icontains=search_query) |
                Q(position__icontains=search_query)
            )

            # Search Contact
            contact_results = Contact.objects.filter(
                Q(email__icontains=search_query) |
                Q(phone__icontains=search_query) |
                Q(region__icontains=search_query) |
                Q(state__icontains=search_query) |
                Q(city__icontains=search_query) |
                Q(subject__icontains=search_query) |
                Q(content__icontains=search_query)
            )

    context = {
        'search_query': search_query,
        'church_mem_results': church_mem_results,
        'contact_results': contact_results,
        'total_unseen': total_unseen,
        'notify_count': notify_count,
    }

    return render(request, 'dashboard/search_page.html', context)



def autocomplete(request):
    term = request.GET.get('term', '').strip()
    suggestions = set()  # Use set to avoid duplicates

    if term:
        # ChurchMember fields
        cm_qs = ChurchMember.objects.filter(
            Q(first_name__icontains=term) |
            Q(last_name__icontains=term) |
            Q(phone__icontains=term) |
            Q(position__icontains=term)
        ).values_list('first_name', 'last_name', 'phone', 'position')

        for first_name, last_name, phone, position in cm_qs:
            suggestions.update([first_name, last_name, phone, position])

        # Contact fields
        contact_qs = Contact.objects.filter(
            Q(email__icontains=term) |
            Q(phone__icontains=term) |
            Q(region__icontains=term) |
            Q(state__icontains=term) |
            Q(city__icontains=term) |
            Q(subject__icontains=term)
        ).values_list('email', 'phone', 'region', 'state', 'city', 'subject')

        for email, phone, region, state, city, subject in contact_qs:
            suggestions.update([email, phone, region, state, city, subject])

    # Remove None and empty strings, limit to 10 suggestions
    filtered = [s for s in suggestions if s][:10]
    return JsonResponse(filtered, safe=False)




# ?================ PRAYER REQUEST FUNCTIONS =================
def prayer_view(request):
    if request.method == 'POST':
        prayer_form = PrayerRequestForm(request.POST)
        if prayer_form.is_valid():
            prayer_form.save()
            messages.success(request, 'Your prayer request has been submitted successfully.')
            return redirect('index')
        
    else:
        prayer_form = PrayerRequestForm()
    return render(request, 'prayer_request/prayer_req.html', locals())