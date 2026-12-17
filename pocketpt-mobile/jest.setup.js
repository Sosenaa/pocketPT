jest.mock('expo-task-manager', () => ({defineTask: jest.fn()}));
beforeEach(() => {
  global.fetch = jest.fn(() => Promise.reject(new Error('Network disabled in PocketPT tests')));
});
