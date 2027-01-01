/* Pure filter contract for Phase 4; does not alter the live interface. */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.SEJE_CATALOG_FILTERS = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  function isReview(journal, taxonomy) {
    return taxonomy.review_filter.values.includes(journal.review_profile);
  }
  function filterJournals(journals, taxonomy, options = {}) {
    const category = options.category || 'all';
    const review = options.review || 'all';
    if (category !== 'all' && !taxonomy.primary_categories.some(c => c.id === category))
      throw new Error('Unknown primary category: ' + category);
    if (review !== 'all' && review !== 'review-journals' &&
        !taxonomy.review_profiles.some(p => p.id === review))
      throw new Error('Unknown review filter: ' + review);
    return journals.filter(j => (category === 'all' || j.category === category) &&
      (review === 'all' || (review === 'review-journals' ? isReview(j, taxonomy) : j.review_profile === review)));
  }
  function counts(journals, taxonomy) {
    return {
      all: journals.length,
      categories: Object.fromEntries(taxonomy.primary_categories.map(c =>
        [c.id, journals.filter(j => j.category === c.id).length])),
      reviews: journals.filter(j => isReview(j, taxonomy)).length,
      reviewProfiles: Object.fromEntries(taxonomy.review_profiles.map(p =>
        [p.id, journals.filter(j => j.review_profile === p.id).length]))
    };
  }
  return Object.freeze({isReview, filterJournals, counts});
});
