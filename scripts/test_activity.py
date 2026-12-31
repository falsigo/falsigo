import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from activity import START, END, render, update


def profile():
    repo = dict(nameWithOwner='owner/code', url='https://github.com/owner/code',
                isPrivate=False, isArchived=False, primaryLanguage={'name': 'Python'})
    return {
        'pinnedItems': {'nodes': [dict(repo, isPrivate=True, nameWithOwner='owner/secret'),
                                  dict(repo, isArchived=True, nameWithOwner='owner/old'),
                                  dict(repo, nameWithOwner='Owner/Owner')]},
        'repositories': {'nodes': [repo]},
        'contributionsCollection': {'contributionCalendar': {'weeks': [
            {'contributionDays': [{'contributionCount': i, 'date': '2026-01-01'}]}
            for i in range(25)]}},
    }


class ActivityTests(unittest.TestCase):
    def test_snapshot(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'assets').mkdir()
            path = root / 'README.md'
            path.write_text(f'header\n{START}\n{END}\nfooter')
            update(root, profile(), 'owner')
            result = path.read_text()
            self.assertTrue(result.startswith('header\n'))
            self.assertTrue(result.endswith('\nfooter'))
            self.assertIn('300 contributions', result)
            self.assertIn('owner/code', result)
            for hidden in ('owner/secret', 'owner/old', 'Owner/Owner'):
                self.assertNotIn(hidden, result)
            for theme in ('light', 'dark'):
                ElementTree.parse(root / f'assets/activity-{theme}.svg')
            update(root, profile(), 'owner')
            self.assertEqual(path.read_text(), result)

    def test_empty_profile(self):
        user = profile()
        user['repositories']['nodes'] = []
        user['contributionsCollection']['contributionCalendar']['weeks'] = []
        content, assets = render(user, 'owner')
        self.assertEqual(content, '[Browse my repositories](https://github.com/owner?tab=repositories)')
        self.assertFalse(assets)

    def test_pins_take_priority(self):
        user = profile()
        repo = user['repositories']['nodes'][0]
        user['pinnedItems']['nodes'].append(dict(repo, nameWithOwner='owner/pin'))
        content, _ = render(user, 'owner')
        self.assertIn('owner/pin', content)
        self.assertNotIn('[owner/code]', content)
