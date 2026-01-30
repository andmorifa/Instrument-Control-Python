import socket
import time
import logging
import numpy as np

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RedPitayaClient:
    """
    A class to handle SCPI communication with RedPitaya hardware via TCP/IP.
    Designed for automated testing and signal acquisition.
    """

    def __init__(self, ip='192.168.1.100', port=5000, timeout=2.0):
        """
        Initialize the connection parameters
        """
                 
        self.ip = ip
        self.port = port
        self.timeout = timeout
        self.socket = None
        self.is_connected = False

    def connect(self):
        """
        Establishes the socket connection to the instrument.
        """
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(self.timeout)
            self.socket.connect((self.ip,self.port))
            self.is_connected = True
            logger.info(f"Connected to RedPitaya at {self.ip}:{self.port}")
        except socket.error as e:
            self.is_connected = False
            logger.error(f"Connection failed to {self.ip}:{self.port}: {e}")
            raise

    def send_cmd(self, command):
        """ 
        Sends a SCPI command to the instrument.
        Example: client.send_cmd('GEN:RST')
        """

        if not self.is_connected:
            raise ConnectionError("Not connected to instrument.")
        
        # In SCPI over TCP, commands usually end with \r\n
        cmd_str = command + '\r\n'
        self.socket.send(cmd_str.encode('utf-8'))
        logger.debug(f"Sent: {command}")

    def query(self, command, buffer_size=4096):
        """ 
        Sends a command and waits for a response (string).
        """
        self.send_cmd(command)
        response = self.socket.recv(buffer_size).decode('utf-8').strip()
        logger.debug(f"Received: {response}")
        return(response)
    
    def close(self):
        """
        Closes the connection safely.
        """
        if self.socket:
            self.socket.close()
            self.is_connected = False
            logger.info("Connection closed.")

    def get_mock_data(self):
        """ 
        Generates a synthetic sine wave with noise.
        Used for testing without physical hardware.
        """
        logger.info("Generating synthetic data (Mock Mode)...")
        t = np.linspace(0, 1, 1024)
        signal = np.sin(2 * np.pi * 50 * t) + 0.1 * np.random.randn(1024)
        return signal

# Test. Only runs when this code is executed directly.

if __name__ == "__main__":
    client = RedPitayaClient(ip='127.0.0.1') # local IP for Mock Mode

    try:
        client.connect()
    except (socket.error, ConnectionError):
        logger.warning("Hardware not detected. Switching to Mock Mode...")

        fake_signal = client.get_mock_data()

        logger.info("Mock signal retrieved succesfully")
        logger.info(f"Signal Analysis - Max value: {np.max(fake_signal):.2f}")
    finally:
        client.close()