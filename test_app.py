"""
Unit Tests for AI Data Center Eco Optimizer
Author: Ary HH (aryhharyanto@proton.me)
"""

import unittest
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

# Import functions from app
from app import (
    calculate_pue,
    calculate_wue,
    calculate_cue,
    calculate_sustainability_score,
    predict_energy_consumption,
    optimize_cooling
)

class TestEcoOptimizer(unittest.TestCase):
    """Test suite for data center eco optimizer calculations"""
    
    def test_calculate_pue(self):
        """Test PUE calculation"""
        # Test normal case
        pue = calculate_pue(150, 100)
        self.assertEqual(pue, 1.5)
        
        # Test zero IT load
        pue = calculate_pue(150, 0)
        self.assertEqual(pue, 0)
        
        # Test perfect efficiency
        pue = calculate_pue(100, 100)
        self.assertEqual(pue, 1.0)
    
    def test_calculate_wue(self):
        """Test WUE calculation"""
        # Test normal case
        wue = calculate_wue(2000, 1000)
        self.assertEqual(wue, 2.0)
        
        # Test zero energy
        wue = calculate_wue(2000, 0)
        self.assertEqual(wue, 0)
        
        # Test efficient case
        wue = calculate_wue(800, 1000)
        self.assertEqual(wue, 0.8)
    
    def test_calculate_cue(self):
        """Test CUE calculation"""
        # Test normal case
        cue = calculate_cue(0.8, 1000)
        self.assertEqual(cue, 0.8)
        
        # Test zero energy
        cue = calculate_cue(0.8, 0)
        self.assertEqual(cue, 0)
    
    def test_calculate_sustainability_score(self):
        """Test sustainability score calculation"""
        # Test excellent score
        score = calculate_sustainability_score(1.2, 1.0, 0.3)
        self.assertGreater(score, 70)
        
        # Test poor score
        score = calculate_sustainability_score(2.0, 3.5, 0.9)
        self.assertLess(score, 50)
        
        # Test boundary: score should not exceed 100
        score = calculate_sustainability_score(1.0, 0.0, 0.0)
        self.assertLessEqual(score, 100)
        
        # Test boundary: score should not be negative
        score = calculate_sustainability_score(3.0, 5.0, 2.0)
        self.assertGreaterEqual(score, 0)
    
    def test_predict_energy_consumption(self):
        """Test energy prediction"""
        # Test with sufficient data
        historical = [100, 102, 101, 105, 103]
        predictions = predict_energy_consumption(historical, 5)
        self.assertIsNotNone(predictions)
        self.assertEqual(len(predictions), 5)
        
        # Test with insufficient data
        historical = [100]
        predictions = predict_energy_consumption(historical, 5)
        self.assertIsNone(predictions)
    
    def test_optimize_cooling(self):
        """Test cooling optimization"""
        # Test normal case
        result = optimize_cooling(100, 50, 1.3)
        self.assertIn('optimal_temp', result)
        self.assertIn('optimal_facility_load', result)
        self.assertIn('status', result)
        
        # Test high rack density
        result = optimize_cooling(100, 80, 1.2)
        self.assertIsNotNone(result['optimal_temp'])
        
        # Verify facility load meets PUE target
        self.assertGreaterEqual(result['optimal_facility_load'], 100 * 1.2)

class TestBenchmarks(unittest.TestCase):
    """Test against industry benchmarks"""
    
    def test_google_benchmark(self):
        """Compare against Google's data center PUE"""
        google_pue = 1.1
        test_pue = calculate_pue(110, 100)
        
        # Our calculation should be close to Google's benchmark
        self.assertAlmostEqual(test_pue, google_pue, places=1)
    
    def test_industry_average(self):
        """Test against industry average PUE of 1.5"""
        industry_avg_pue = 1.5
        test_pue = calculate_pue(150, 100)
        
        self.assertEqual(test_pue, industry_avg_pue)
    
    def test_wue_benchmark(self):
        """Test against industry WUE benchmark"""
        # Good WUE should be < 2.5 L/kWh
        good_wue = calculate_wue(2000, 1000)
        self.assertLess(good_wue, 2.5)
        
        # Excellent WUE should be < 1.0 L/kWh
        excellent_wue = calculate_wue(800, 1000)
        self.assertLess(excellent_wue, 1.0)

class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions"""
    
    def test_extreme_pue(self):
        """Test extremely high PUE scenarios"""
        # Very inefficient data center
        pue = calculate_pue(300, 100)
        self.assertEqual(pue, 3.0)
        
        # Should not produce negative PUE
        pue = calculate_pue(50, 100)
        self.assertGreater(pue, 0)
    
    def test_sustainability_score_boundaries(self):
        """Test sustainability score at boundaries"""
        # Perfect score
        score = calculate_sustainability_score(1.0, 0.0, 0.0)
        self.assertEqual(score, 100)
        
        # Worst possible inputs
        score = calculate_sustainability_score(5.0, 10.0, 5.0)
        self.assertGreaterEqual(score, 0)
        self.assertLessEqual(score, 100)
    
    def test_zero_values(self):
        """Test handling of zero values"""
        # Zero IT load
        pue = calculate_pue(100, 0)
        self.assertEqual(pue, 0)
        
        # Zero water consumption
        wue = calculate_wue(0, 1000)
        self.assertEqual(wue, 0)

class TestFormulas(unittest.TestCase):
    """Test formula accuracy against known scenarios"""
    
    def test_pue_formula(self):
        """Verify PUE formula: Total Facility / IT Equipment"""
        it_load = 100  # kW
        cooling = 40   # kW
        lighting = 5   # kW
        ups_loss = 5   # kW
        
        total_facility = it_load + cooling + lighting + ups_loss
        expected_pue = total_facility / it_load
        
        calculated_pue = calculate_pue(total_facility, it_load)
        self.assertEqual(calculated_pue, expected_pue)
    
    def test_wue_formula(self):
        """Verify WUE formula: Total Water (L) / IT Energy (kWh)"""
        annual_water = 2_190_000  # liters
        annual_it_kwh = 876_000   # kWh
        
        expected_wue = annual_water / annual_it_kwh
        calculated_wue = calculate_wue(annual_water, annual_it_kwh)
        
        self.assertAlmostEqual(calculated_wue, expected_wue, places=2)
    
    def test_sustainability_formula(self):
        """Verify sustainability score formula"""
        pue = 1.3
        wue = 2.0
        cue = 0.4
        
        expected_score = 100 - (pue - 1) * 20 - wue * 10 - cue * 30
        calculated_score = calculate_sustainability_score(pue, wue, cue)
        
        self.assertAlmostEqual(calculated_score, expected_score, places=1)

class TestRealisticScenarios(unittest.TestCase):
    """Test realistic data center scenarios"""
    
    def test_small_dc_scenario(self):
        """Test small data center (50 racks, 500kW IT)"""
        it_load = 500  # kW
        facility_load = 250  # kW (50% overhead)
        
        pue = calculate_pue(it_load + facility_load, it_load)
        
        # Small DCs typically have PUE 1.4-1.6
        self.assertGreaterEqual(pue, 1.4)
        self.assertLessEqual(pue, 1.6)
    
    def test_ai_dc_scenario(self):
        """Test AI data center with high density"""
        it_load = 2000  # kW
        facility_load = 600  # kW (30% overhead with efficient liquid cooling)
        
        pue = calculate_pue(it_load + facility_load, it_load)
        
        # AI DCs with liquid cooling should achieve PUE 1.2-1.4
        self.assertGreaterEqual(pue, 1.2)
        self.assertLessEqual(pue, 1.4)
    
    def test_tropical_climate_wue(self):
        """Test WUE in tropical climate (high evaporation)"""
        annual_it_kwh = 876_000
        wue_target = 2.5  # L/kWh
        evaporation_loss = 0.35  # 35%
        
        water_consumption = annual_it_kwh * wue_target * (1 + evaporation_loss)
        calculated_wue = calculate_wue(water_consumption, annual_it_kwh)
        
        # Tropical climate WUE typically 2.5-4.0 L/kWh
        self.assertGreaterEqual(calculated_wue, 2.5)
        self.assertLessEqual(calculated_wue, 4.0)

def run_tests():
    """Run all tests and display results"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestEcoOptimizer))
    suite.addTests(loader.loadTestsFromTestCase(TestBenchmarks))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    suite.addTests(loader.loadTestsFromTestCase(TestFormulas))
    suite.addTests(loader.loadTestsFromTestCase(TestRealisticScenarios))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
