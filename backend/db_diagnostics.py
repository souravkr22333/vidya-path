import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.db.models import Count
from prediction.models import College, CutoffData


def main():
    print('=== College categories distribution ===')
    for row in College.objects.values('category').annotate(cnt=Count('id')).order_by('-cnt'):
        print(row)

    print('\n=== Cutoff exam_type distribution ===')
    for row in CutoffData.objects.values('exam_type').annotate(cnt=Count('id')).order_by('-cnt'):
        print(row)

    print('\n=== Cutoff rows by (exam_type, college.category) ===')
    qs = (
        CutoffData.objects
        .values('exam_type', 'college__category')
        .annotate(cnt=Count('id'))
        .order_by('-cnt')
    )
    for row in qs:
        print(row)

    print('\n=== Presence check for MAINS cutoffs by college.category ===')
    for cat in ['IIT', 'IIIT', 'PRIVATE', 'NIT', 'GFTI', 'STATE']:
        exists = CutoffData.objects.filter(exam_type='MAINS', college__category=cat).exists()
        cnt = CutoffData.objects.filter(exam_type='MAINS', college__category=cat).count()
        print(f"{cat}: exists={exists}, count={cnt}")


if __name__ == '__main__':
    main()

