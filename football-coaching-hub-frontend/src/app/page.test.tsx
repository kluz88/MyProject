import { render, screen } from '@testing-library/react'
import Home from './page'

it('renders the heading', () => {
  render(<Home />)

  const heading = screen.getByRole('heading', {
    name: /hello world/i,
  })

  expect(heading).toBeInTheDocument()
})
