use strict;
use warnings;
use Encode ();
my $bytes = pack('C*', 0xc3, 0xa5);
my $unicode = Encode::decode('UTF-8', $bytes);
my $encoded = Encode::encode('UTF-8', $unicode);
printf "decoded_codepoint=U+%04X\nencoded_bytes=%s\n", ord($unicode), unpack('H*', $encoded);
