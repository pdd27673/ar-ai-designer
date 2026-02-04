import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { RoomUploader } from '../RoomUploader';

global.fetch = jest.fn();

describe('RoomUploader', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('renders upload UI', () => {
    render(<RoomUploader onAnalysisReady={jest.fn()} />);
    expect(screen.getByText('1. Upload a room photo')).toBeInTheDocument();
    expect(screen.getByText('Analyze room')).toBeInTheDocument();
  });

  it('disables button when no file selected', () => {
    render(<RoomUploader onAnalysisReady={jest.fn()} />);
    const button = screen.getByText('Analyze room');
    expect(button).toBeDisabled();
  });

  it('calls API on submit', async () => {
    const mockAnalysis = {
      analysis: {
        id: 'test-id',
        imageHash: 'hash',
        styleTags: ['modern'],
        dimensions: { widthCm: 450, depthCm: 350, heightCm: 250 },
        notes: 'test',
        createdAt: '2024-01-01'
      }
    };

    (global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => mockAnalysis
    });

    const onAnalysisReady = jest.fn();
    render(<RoomUploader onAnalysisReady={onAnalysisReady} />);

    const file = new File(['test'], 'test.png', { type: 'image/png' });
    const input = screen.getByRole('textbox', { hidden: true }) as HTMLInputElement;
    
    fireEvent.change(input, { target: { files: [file] } });
    
    const button = screen.getByText('Analyze room');
    fireEvent.click(button);

    await waitFor(() => {
      expect(onAnalysisReady).toHaveBeenCalledWith(mockAnalysis.analysis);
    });
  });
});
