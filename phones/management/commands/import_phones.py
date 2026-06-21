import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from phones.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV-файла'

    def handle(self, *args, **options):
        csv_file = 'phones.csv'

        self.stdout.write(f'Начинаю импорт из файла: {csv_file}')

        try:
            with open(csv_file, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')

                created_count = 0
                updated_count = 0
                error_count = 0

                for row_num, row in enumerate(reader, start=2):
                    try:
                        if not row.get('id') or not row.get('name'):
                            error_count += 1
                            continue

                        phone_data = {
                            'id': int(row['id']),
                            'name': row['name'].strip(),
                            'price': float(row['price'].replace(',', '.')),
                            'image': row['image'].strip(),
                            'release_date': datetime.strptime(row['release_date'].strip(), '%Y-%m-%d').date(),
                            'lte_exists': row['lte_exists'].strip() in ['+', 'True', 'true', '1', 'Да', 'да'],
                            'slug': slugify(row['name'].strip())
                        }

                        phone, created = Phone.objects.get_or_create(
                            id=phone_data['id'],
                            defaults=phone_data
                        )

                        if created:
                            created_count += 1
                            self.stdout.write(f'✅ Создан: {phone.name}')
                        else:
                            for key, value in phone_data.items():
                                if key != 'id':
                                    setattr(phone, key, value)
                            phone.save()
                            updated_count += 1
                            self.stdout.write(f'🔄 Обновлен: {phone.name}')

                    except Exception as e:
                        error_count += 1
                        self.stdout.write(f'❌ Строка {row_num}: Ошибка - {str(e)}')

                self.stdout.write('\n' + '=' * 50)
                self.stdout.write('✅ Импорт завершен!')
                self.stdout.write(f'Создано: {created_count}')
                self.stdout.write(f'Обновлено: {updated_count}')
                self.stdout.write(f'Ошибок: {error_count}')

        except FileNotFoundError:
            self.stdout.write(f'❌ Файл не найден: {csv_file}')
        except Exception as e:
            self.stdout.write(f'❌ Ошибка: {str(e)}')