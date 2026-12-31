import unittest
import log_sampler_filter as m


class TestLogSamplerFilter(unittest.TestCase):
    def test_levels(self):
        sampler=m.LogSampler(min_level="WARNING",sample_rate=0)
        self.assertFalse(sampler.should_log("INFO","x")); self.assertTrue(sampler.should_log("ERROR","x"))
    def test_deterministic_sampling(self):
        sampler=m.LogSampler(sample_rate=0.5)
        keys=[f"req{i}" for i in range(200)]
        kept=[k for k in keys if sampler.should_log("INFO",k)]
        self.assertEqual(kept,[k for k in keys if sampler.should_log("INFO",k)])
        self.assertTrue(60<len(kept)<140)


if __name__ == '__main__':
    unittest.main()
