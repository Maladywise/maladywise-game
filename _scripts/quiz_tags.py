# -*- coding: utf-8 -*-
"""Stamp data-tags on each quiz section so quizkit can pull shared questions.

A quiz with no bank file of its own gets its depth from the shared pool, so the
tags are what stop those quizzes repeating the same twelve questions.
"""
import io, os, glob, re, json

# Each quiz slug -> the shared-pool topics it should draw from. A quiz may take
# several, which is the whole point: a liver question can reach the gastro quiz too.
TAGS = {
    'wilson-disease': 'liver,labs,neuro',
    'concussion': 'neuro,emergency',
    'marfan-syndrome': 'cardio,anatomy,rheum',
    'gout': 'rheum,nutrition,renal',
    'type-1-diabetes': 'endocrine,nutrition,history',
    'eczema': 'derm',
    'sleep-apnoea': 'resp,sleep',
    'pneumonia': 'resp,id',
    'ibs': 'gastro,nutrition',
    'lupus': 'rheum,derm,labs',
    'osteoarthritis': 'rheum,anatomy',
    'tropical-medicine': 'id,travel,history',
    'epilepsy': 'neuro,pharm',
    'off-label-medicines': 'pharm,history',
    'pots': 'cardio,neuro',
    'guillain-barre-syndrome': 'neuro,id',
    'myasthenia-gravis': 'neuro,pharm',
    # 25 Dec 2026: no tags. The three terminology sections are vocabulary quizzes;
    # borrowed anatomy trivia is off-theme however well it matches a tag.
    'dementia': 'neuro',
    'dosage-calculation': 'pharm',
    'hyperthyroidism': 'endocrine,labs',
    'endometriosis': 'obgyn',
    'uti': 'renal,id',
    'nuclear-medicine': 'imaging,labs',
    'menopause': 'obgyn,endocrine',
    'pcos': 'obgyn,endocrine',
    'mri': 'imaging,anatomy',
    'kawasaki-disease': 'paeds,id,cardio',
    'haemochromatosis': 'liver,haem,labs',
    'shingles': 'id,derm,neuro',
    'rheumatoid-arthritis': 'rheum,labs',
    'sarcoidosis': 'resp,rheum',
    'huntingtons-disease': 'neuro',
    'vertigo': 'neuro,ent',
    'psoriasis': 'derm,rheum',
    'heart-failure': 'cardio,pharm,renal',
    'adhd': 'neuro,pharm',
    'sepsis': 'id,emergency',
    # quizzes that already have a bank file still benefit from the shared pool
    'atrial-fibrillation': 'cardio,pharm',
    'osteoporosis': 'rheum,endocrine,nutrition',
    'anaemia': 'haem,nutrition,labs',
    'addisons-disease': 'endocrine,labs',
    'coeliac-disease': 'gastro,nutrition',
    'fatty-liver': 'liver,nutrition,alcohol',
    'ecg': 'cardio',
    'asthma': 'resp',
    'copd': 'resp',
    'stroke': 'neuro,emergency,cardio',
    'migraine': 'neuro,pharm',
    'depression': 'psych,pharm',
    'anxiety': 'psych',
    'chronic-kidney-disease': 'renal,labs',
    'kidney-stones': 'renal,nutrition',
    'thyroid': 'endocrine,labs',
    'hypertension': 'cardio,pharm,renal',
    'cholesterol': 'cardio,nutrition',
    'type-2-diabetes': 'endocrine,nutrition',
    'melanoma': 'derm',
    'acne': 'derm',
    'pharmacology': 'pharm,tox,history',
    'infectious-diseases': 'id,travel,history',
    'anatomy': 'anatomy,history',
    'emergency-medicine': 'emergency,tox,cardio',
}


def main():
    done = skipped = 0
    for slug, tags in sorted(TAGS.items()):
        p = '%s-quiz/index.html' % slug
        if not os.path.exists(p):
            skipped += 1
            continue
        s = io.open(p, encoding='utf-8').read()
        if 'class="qk"' not in s and 'section.qk' not in s and 'qk-list' not in s:
            skipped += 1
            continue
        new = re.sub(r'(<section[^>]*\bclass="[^"]*\bqk\b[^"]*")( data-tags="[^"]*")?',
                     lambda m: m.group(1) + ' data-tags="%s"' % tags, s, count=1)
        if new == s:
            skipped += 1
            continue
        io.open(p, 'w', encoding='utf-8').write(new)
        done += 1
    print('quiz_tags: tagged %d, skipped %d' % (done, skipped))


if __name__ == '__main__':
    main()
