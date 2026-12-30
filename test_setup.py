import base64
import io
import unittest
from unittest.mock import patch
import setup


class SetupTest(unittest.TestCase):
    def test_config(self):
        host, path = setup.parse('rtsps://192.168.1.2:7441/example?enableSrtp')
        self.assertEqual((host, path), ('192.168.1.2', '/example'))
        data = base64.b64decode(setup.encode('wifi', 'test', host, [('Gate', path)])[4:])
        self.assertEqual(len(data), 2707)
        self.assertEqual(data[114:119], b'\x01Gate')
        self.assertEqual(data[138:146], b'/example')
        with self.assertRaises(ValueError):
            setup.parse('rtsp://user:pass@192.168.1.2:7447/test')

    @patch('socket.create_connection')
    def test_recorder(self, connect):
        sock = connect.return_value.__enter__.return_value
        for codec in (b'H264', b'H265'):
            body = b'm=video 0 RTP/AVP 96\r\na=rtpmap:96 '+codec+b'/90000\r\n'
            sock.makefile.return_value = io.BytesIO(
                b'RTSP/1.0 200 OK\r\nContent-Length: %d\r\n\r\n' % len(body)+body)
            if codec == b'H264':
                setup.probe('192.168.1.2', '/example')
            else:
                with self.assertRaises(ValueError):
                    setup.probe('192.168.1.2', '/example')


if __name__ == '__main__':
    unittest.main()
