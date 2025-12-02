import binascii
import struct

class ISO8583Parser:
    """
    A lightweight, zero-dependency ISO 8583 parser.
    Designed for quick debugging and validation of payment message hex dumps.
    """

    def __init__(self, hex_data):
        """
        Initialize with a raw hex string.
        """
        self.raw_hex = hex_data.strip().replace(" ", "")
        try:
            self.data_bytes = binascii.unhexlify(self.raw_hex)
        except binascii.Error:
            raise ValueError("Invalid hex string provided.")
        
        self.mti = None
        self.bitmap = None
        self.active_fields = []
        self.parsed_data = {}

    def parse(self):
        """
        Main parsing driver. 
        Currently supports MTI and Primary Bitmap parsing.
        """
        cursor = 0
        
        # 1. Parse MTI (First 2 bytes / 4 nibbles in standard BCD/Binary ISO)
        # Adjust logic if your implementation uses ASCII encoding (4 bytes)
        # Here we assume standard binary/BCD packed format often seen in logs.
        self.mti = self.raw_hex[0:4] 
        cursor += 2 # bytes

        # 2. Parse Primary Bitmap (Next 8 bytes / 16 hex chars)
        bitmap_bytes = self.data_bytes[cursor : cursor + 8]
        self.bitmap = binascii.hexlify(bitmap_bytes).decode('utf-8').upper()
        self._decode_bitmap(bitmap_bytes)
        cursor += 8

        return {
            "mti": self.mti,
            "bitmap": self.bitmap,
            "active_fields": self.active_fields
        }

    def _decode_bitmap(self, bitmap_bytes):
        """
        Decodes the primary bitmap to identify present fields.
        """
        # Convert bytes to a binary string
        binary_string = ""
        for byte in bitmap_bytes:
            binary_string += f"{byte:08b}"
        
        # ISO 8583 fields are 1-indexed. 
        # Bit 0 corresponds to Field 1 (Secondary Bitmap), Bit 1 to Field 2, etc.
        for i, bit in enumerate(binary_string):
            if bit == '1':
                field_num = i + 1
                self.active_fields.append(field_num)

    def parse_llvar(self, data_bytes):
        """
        Helper to parse LLVAR fields (2-digit length indicator).
        Returns (length, value_bytes, total_consumed_bytes).
        Assumes length is encoded in BCD or ASCII digits depending on spec.
        This is a generic implementation assuming ASCII length for readability.
        """
        # Example implementation for ASCII length
        try:
            length_str = data_bytes[0:2].decode('utf-8')
            length = int(length_str)
            value = data_bytes[2 : 2 + length]
            return length, value, 2 + length
        except Exception:
            # Fallback or specific logic for BCD length would go here
            return 0, b"", 0

    def parse_lllvar(self, data_bytes):
        """
        Helper to parse LLLVAR fields (3-digit length indicator).
        """
        try:
            length_str = data_bytes[0:3].decode('utf-8')
            length = int(length_str)
            value = data_bytes[3 : 3 + length]
            return length, value, 3 + length
        except Exception:
            return 0, b"", 0
