"""Category emoji become names of drawn icons; an age range may be open-ended.

The five seeded emoji (and a few likely ones) map onto the icon set. Anything
else becomes blank, which the templates draw as a toy box.
"""

from django.db import migrations, models

EMOJI_TO_ICON = {
    "🧱": "blocks",
    "🚗": "car",
    "🧸": "bear",
    "🪁": "kite",
    "🧩": "puzzle",
    "⚽": "ball",
    "🚂": "train",
    "🖍️": "crayon",
}


def emoji_to_icon(apps, schema_editor):
    Category = apps.get_model("toymodule", "Category")
    for category in Category.objects.all():
        category.glyph = EMOJI_TO_ICON.get(category.glyph, "")
        category.save(update_fields=["glyph"])


def icon_to_emoji(apps, schema_editor):
    back = {icon: emoji for emoji, icon in EMOJI_TO_ICON.items()}
    Category = apps.get_model("toymodule", "Category")
    for category in Category.objects.all():
        category.glyph = back.get(category.glyph, "")
        category.save(update_fields=["glyph"])


class Migration(migrations.Migration):

    dependencies = [("toymodule", "0021_product_quantity")]

    operations = [
        migrations.RunPython(emoji_to_icon, icon_to_emoji),
        migrations.AlterField(
            model_name="category",
            name="glyph",
            field=models.CharField(
                blank=True,
                choices=[
                    ("blocks", "Blocks"),
                    ("car", "Car"),
                    ("bear", "Bear"),
                    ("kite", "Kite"),
                    ("puzzle", "Puzzle"),
                    ("ball", "Ball"),
                    ("train", "Train"),
                    ("crayon", "Crayon"),
                ],
                help_text="Icon shown on the category card.",
                max_length=8,
            ),
        ),
        # A new default only: toys already on the shelf keep the ages they have.
        migrations.AlterField(
            model_name="product", name="age_max", field=models.PositiveSmallIntegerField(default=99)
        ),
        migrations.AlterField(
            model_name="product",
            name="badge",
            field=models.CharField(
                blank=True,
                choices=[("", "No badge"), ("new", "New"), ("best", "Best seller"), ("top", "Top rated")],
                default="",
                max_length=8,
            ),
        ),
        migrations.AlterField(
            model_name="product",
            name="is_featured",
            field=models.BooleanField(default=False, help_text="Shown in the homepage 'Toys to start with' row."),
        ),
    ]
