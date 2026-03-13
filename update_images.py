import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmermarketplace.settings')
django.setup()

from marketplace.models import Vegetable

mappings = {
    'Green Peas': r'C:\Users\Vignesh\.gemini\antigravity\brain\b9899187-68a4-4a18-85a8-00cc800955ec\media__1773307267524.jpg',
    'Corn': r'C:\Users\Vignesh\.gemini\antigravity\brain\b9899187-68a4-4a18-85a8-00cc800955ec\media__1773307294075.jpg',
    'Broccoli': r'C:\Users\Vignesh\.gemini\antigravity\brain\b9899187-68a4-4a18-85a8-00cc800955ec\media__1773307340685.jpg',
    'Cucumber': r'C:\Users\Vignesh\.gemini\antigravity\brain\b9899187-68a4-4a18-85a8-00cc800955ec\media__1773307362206.jpg',
    'Sweet Potato': r'C:\Users\Vignesh\.gemini\antigravity\brain\b9899187-68a4-4a18-85a8-00cc800955ec\media__1773307434731.jpg'
}

for veg_name, file_path in mappings.items():
    print(f'Updating {veg_name}...')
    if os.path.exists(file_path):
        veg_qs = Vegetable.objects.filter(name__iexact=veg_name)
        for veg in veg_qs:
            ext = os.path.splitext(file_path)[1]
            safe_name = veg_name.lower().replace(' ', '_')
            with open(file_path, 'rb') as f:
                veg.image.save(f'{safe_name}{ext}', File(f), save=True)
            print(f'Successfully updated image for {veg_name}')
    else:
        print(f'File not found: {file_path}')
