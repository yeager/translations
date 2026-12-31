import unittest
from unittest.mock import Mock, patch

import ddtp_write_gate


class WriteGateTests(unittest.TestCase):
    def test_assistant_decisions_cannot_cast_votes(self):
        for account in ('malin', 'axel', 'alma'):
            client = Mock()
            token = ddtp_write_gate._documented_decision.set(dict(
                package='pkg', account=account, source_sha256='s', candidate_sha256='c'))
            package = ddtp_write_gate._review_package.set('pkg')
            try:
                with self.assertRaises(PermissionError):
                    ddtp_write_gate.paced_submit_review(client, 'pkg', action='accept',
                        review_identity=(account, 's', 'c'), before_write=lambda: None)
                client.submit_review.assert_not_called()
            finally:
                ddtp_write_gate._review_package.reset(package)
                ddtp_write_gate._documented_decision.reset(token)

    def test_documented_review_requires_exact_identity_and_recheck(self):
        client = Mock()
        token = ddtp_write_gate._documented_decision.set(dict(
            package='pkg', account='malin', source_sha256='s', candidate_sha256='c'))
        package = ddtp_write_gate._review_package.set('pkg')
        try:
            for identity, recheck, comment in [
                (('malin', 's', 'wrong'), lambda: None, 'Assistant comparison'),
                (('malin', 's', 'c'), None, 'Assistant comparison'),
                (('malin', 's', 'c'), lambda: None, '')]:
                with self.assertRaises(PermissionError):
                    ddtp_write_gate.paced_submit_review(client, 'pkg', action='accept',
                        review_identity=identity, before_write=recheck, comment=comment)
            client.submit_review.assert_not_called()
            ddtp_write_gate.paced_submit_review(client, 'pkg', action='accept',
                review_identity=('malin', 's', 'c'), before_write=lambda: None,
                comment='Separate assistant source comparison')
            client.submit_review.assert_called_once()
        finally:
            ddtp_write_gate._review_package.reset(package)
            ddtp_write_gate._documented_decision.reset(token)

    def test_only_request_is_paced(self):
        client = Mock()

        def submit_review(name, action, request_write):
            client.read_before()
            result = request_write("review/" + name, data={"accept": action})
            client.read_after()
            return result

        client.submit_review.side_effect = submit_review
        client._request.return_value = (200, "ok")
        with patch.object(ddtp_write_gate, "paced_write",
                          side_effect=lambda fn, *a, **kw: fn(*a, **kw)) as gate:
            with ddtp_write_gate.attested_review_authorization("pkg", human_decision=dict(attested=True, reviewer="malin", package="pkg", packet_sha256="p", source_sha256="s", candidate_sha256="c")):
                self.assertEqual(ddtp_write_gate.paced_submit_review(client, "pkg", "accept",
                                 before_write=client.recheck),
                                 (200, "ok"))
        gate.assert_called_once()
        client.recheck.assert_called_once()
        client._request.assert_called_once_with("review/pkg", data={"accept": "accept"})
        client.read_before.assert_called_once()
        client.read_after.assert_called_once()

    def test_accept_requires_matching_package_authorization(self):
        client = Mock()
        with ddtp_write_gate.attested_review_authorization("other", human_decision=dict(attested=True, reviewer="malin", package="other", packet_sha256="p", source_sha256="s", candidate_sha256="c")):
            with self.assertRaises(PermissionError):
                ddtp_write_gate.paced_submit_review(client, "pkg", "accept")
        client.submit_review.assert_not_called()


if __name__ == "__main__":
    unittest.main()
