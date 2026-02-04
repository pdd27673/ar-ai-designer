import { render, screen, fireEvent } from '@testing-library/react';
import { Recommendations } from '../Recommendations';
import type { Recommendation } from '@shared/types';

const mockRecommendations: Recommendation[] = [
  {
    item: {
      id: 'sofa-001',
      name: 'Test Sofa',
      category: 'sofa',
      dimensions: { widthCm: 210, depthCm: 90, heightCm: 80 },
      styleTags: ['modern'],
      modelUrl: 'https://example.com/model.glb'
    },
    score: 2.5,
    reason: 'Matches your style',
    productLinks: [
      {
        id: 'link-001',
        furnitureItemId: 'sofa-001',
        retailer: 'Wayfair',
        url: 'https://example.com/product',
        price: '$899'
      }
    ]
  }
];

describe('Recommendations', () => {
  it('renders recommendations list', () => {
    render(<Recommendations recommendations={mockRecommendations} onSelect={jest.fn()} />);
    expect(screen.getByText('Test Sofa')).toBeInTheDocument();
    expect(screen.getByText('sofa')).toBeInTheDocument();
  });

  it('calls onSelect when preview clicked', () => {
    const onSelect = jest.fn();
    render(<Recommendations recommendations={mockRecommendations} onSelect={onSelect} />);
    
    const button = screen.getByText('Preview');
    fireEvent.click(button);
    
    expect(onSelect).toHaveBeenCalledWith('sofa-001');
  });
});
