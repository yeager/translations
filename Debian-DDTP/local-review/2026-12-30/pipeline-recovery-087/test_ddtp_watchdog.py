import unittest
from unittest.mock import patch
from ddtp_watchdog import queue_stalls, daemon_activity, unit_health, DAEMONS, FINITE_JOBS


class QueueStallTests(unittest.TestCase):
    def test_completed_fallback_is_finite(self):
        self.assertNotIn('ddtp-fallback-pipeline', DAEMONS)
        self.assertIn('ddtp-fallback-pipeline', FINITE_JOBS)
        props={'LoadState':'loaded','ActiveState':'inactive','Result':'success'}
        self.assertEqual(unit_health('ddtp-fallback-pipeline.service',props)[0],'ok')

    def test_intake_uses_heartbeat(self):
        with patch('ddtp_watchdog.read_json', return_value={'timestamp': 123, 'phase': 'waiting'}):
            self.assertEqual(daemon_activity('ddtp-autonomous-intake', 150), (123, 'waiting'))

    def test_missing_heartbeat_is_unknown(self):
        with patch('ddtp_watchdog.read_json', return_value={}):
            self.assertEqual(daemon_activity('ddtp-autonomous-intake', 150), (None, 'unknown'))

    def test_waits_then_warns_until_completion(self):
        queues = {'stages': {'submit': {'queued': 3, 'done': 4}},
                  'last_done_at': {'submit': 10}}
        alerts, state = queue_stalls(queues, {}, 100, threshold=60)
        self.assertFalse(alerts)
        alerts, state = queue_stalls(queues, state, 160, threshold=60)
        self.assertEqual(alerts, [('submit', 3, 60)])
        queues['stages']['submit']['done'] += 1
        alerts, state = queue_stalls(queues, state, 161, threshold=60)
        self.assertFalse(alerts)

    def test_idle_stage_does_not_warn(self):
        alerts, state = queue_stalls(
            {'stages': {'review': {'needs_check': 200}}}, {}, 100)
        self.assertEqual((alerts, state), ([], {}))

    def test_new_completion_timestamp_resets_stall(self):
        queues = {'stages': {'review': {'leased': 1, 'done': 2}},
                  'last_done_at': {'review': 10}}
        _, state = queue_stalls(queues, {}, 100, threshold=60)
        queues['last_done_at']['review'] = 20
        alerts, _ = queue_stalls(queues, state, 200, threshold=60)
        self.assertFalse(alerts)


if __name__ == '__main__':
    unittest.main()
