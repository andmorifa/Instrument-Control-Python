import matplotlib.pyplot as plt
import numpy as np
from redpitaya_client import RedPitayaClient
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def plot_acquired_signal(data):
    """
    Creates a plot of the time-domain signal.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(data, color="#0b15a5", linewidth=1.5, label='Signal (Mock Mode)')

    plt.title('Acquired Signal from RedPitaya', fontsize=14, fontweight='bold')
    plt.xlabel('Sample Index', fontsize=12)
    plt.ylabel('Amplitude (V)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.tight_layout()

    # plt.savefig('data/acquired_signal.png', dpi=300) # Uncomment to save the figure

    logger.info("Displaying the acquired signal plot.")
    plt.show()

if __name__ == "__main__":
    # Initialize RedPitaya client in Mock Mode
    client = RedPitayaClient()

    try:
        # Connect to RedPitaya (in real mode, this would connect to hardware)
        client.connect()

        # Acquire signal data (mock data in this case)
        signal_data = client.get_mock_data()

        # Plot the acquired signal
        plot_acquired_signal(signal_data)

    except Exception as e:
        logger.warning(f"Hardware connection skipped or failed: {e}")
        logger.info("Running in Mock Mode with synthetic data...")

        # Just for demonstration, generate and plot mock data
        signal_data = client.get_mock_data()
        plot_acquired_signal(signal_data)
        
    finally:
        client.close()